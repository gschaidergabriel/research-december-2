#!/usr/bin/env python3
"""Verify pinned public assets (fetch), then run deterministic local reviews (run)."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
MODELS = json.loads((ROOT / 'models.json').read_text())
ASSETS = ROOT / 'assets'
RUNS = ROOT / 'runs'
RUNNER_DIGEST = '610f8ee108c2220f767e59a6a24a5c244ccba93f3f55d0ee8f1c4cd4faf7b940'
RUNNER_NAME = 'llama-b13004-bin-ubuntu-x64.tar.gz'
RUNNER_URL = 'https://github.com/ggml-org/llama.cpp/releases/download/b13004/' + RUNNER_NAME
RUNNER = ROOT / 'llama-b13004' / 'llama-completion'

def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def fetch_runner():
    archive = ROOT / RUNNER_NAME
    if not archive.exists():
        subprocess.run(['curl', '-fsSL', '--retry', '2', RUNNER_URL, '-o', str(archive)], check=True)
    if sha256(archive) != RUNNER_DIGEST:
        raise ValueError('runner hash mismatch')
    subprocess.run(['tar', '-xzf', str(archive), '-C', str(ROOT)], check=True)

def fetch(model):
    path = ASSETS / model['file']
    url = f"https://huggingface.co/{model['repo']}/resolve/{model['revision']}/{quote(model['file'])}"
    if path.is_file() and sha256(path) == model['sha256']:
        print('already verified', model['role'], flush=True)
        return
    head = subprocess.check_output(['curl', '-fsSL', '--retry', '2', '-D', '-', '-r', '0-31', str(url)+'?verify=1'], timeout=120)
    range_value = re.search(rb'(?im)^content-range: bytes 0-31/(\d+)', head)
    if not range_value or int(range_value.group(1)) != model['bytes'] or head[-32:-28] != b'GGUF':
        raise ValueError(f'invalid range/magic for {model["role"]}')
    linked = re.search(rb'(?im)^x-linked-etag: "?([0-9a-f]{64})', head)
    if not linked or linked.group(1).decode() != model['sha256']:
        raise ValueError(f'mismatched LFS digest header for {model["role"]}')
    temporary = path.with_suffix('.part')
    subprocess.run(['curl', '-fsSL', '--retry', '2', '--max-time', '400', '-o', str(temporary), str(url)+'?download=true'], check=True)
    if temporary.stat().st_size != model['bytes'] or sha256(temporary) != model['sha256']:
        raise ValueError(f'invalid full-model file for {model["role"]}')
    temporary.rename(path)
    print('verified', model['role'], model['bytes'], flush=True)

def run(model, reviewed=False):
    path = ASSETS / model['file']
    if sha256(path) != model['sha256']:
        raise ValueError(f'local model digest changed for {model["role"]}')
    prompt = (ROOT / 'abstract.txt').read_text() + (
        '\nYou are reviewing the design as the ' + model['role'] + ' specialist. '
        'Answer the question in plain English. Supply one specific risk, one test, and one pass condition. '
        'Use at most three short sentences. Never invent measurements or claim you ran a test.\n'
        'Question: ' + model['question']
    )
    if reviewed:
        paragraph = (ROOT / 'abstract.txt').read_text().splitlines()[0]
        prompt = (
            'Give a concrete engineering review of the following proposal. '
            'Do not repeat the question. Use three short lines headed Risk, Test, and Pass. '
            'State a proposed test, never an invented result.\n'
            f'{paragraph}\n'
            f"Reviewer role: {model['role']}.\n"
            f"Question: {model['question']}"
        )
    out = (ROOT / 'runs-review' if reviewed else RUNS) / model['role']
    out.mkdir(exist_ok=True)
    (out / 'prompt.txt').write_text(prompt)
    args = ['--offline', '--model', str(path), '--single-turn', '--conversation', '--jinja', '--simple-io',
            '--no-display-prompt', '--threads', '2', '--threads-batch', '2', '--n-gpu-layers', '0',
            '--ctx-size', '1024', '--n-predict', '128', '--seed', '42', '--temp', '0',
            '--no-warmup', '--reasoning', 'off', '--color', 'off', '--file', str(out / 'prompt.txt')]
    if reviewed and model['role'] == 'Rust':
        args.extend(['--chat-template-file', str(ROOT / 'qwen3-no-thinking.jinja')])
    env = {'PATH': os.defpath, 'HOME': str(ROOT), 'LC_ALL': 'C.UTF-8', 'LLAMA_ARG_OFFLINE': '1'}
    started = time.perf_counter()
    result = subprocess.run([sys.executable, str(ROOT / 'local_only.py'), str(RUNNER), *args], capture_output=True, text=True, input='', env=env, timeout=180)
    info = {'role': model['role'], 'args': args, 'seconds': round(time.perf_counter() - started, 4),
            'returncode': result.returncode, 'model_sha256': model['sha256']}
    (out / 'stdout.txt').write_text(result.stdout)
    (out / 'stderr.txt').write_text(result.stderr)
    (out / 'run.json').write_text(json.dumps(info, indent=2)+'\n')
    print(info['role'], info['returncode'], info['seconds'], flush=True)
    if result.returncode or not result.stdout.strip():
        raise RuntimeError(f'failed inference: {model["role"]}')

def run_parallel(function, models, workers):
    failed = []
    with ThreadPoolExecutor(workers) as pool:
        jobs = {pool.submit(function, model): model for model in models}
        for job, model in jobs.items():
            try:
                job.result()
            except Exception as exc:
                print(model['role'], str(exc), file=sys.stderr, flush=True)
                failed.append(model['role'])
    if failed:
        raise SystemExit(1)

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    selected = [m for m in MODELS if len(sys.argv) == 2 or m['role'] in sys.argv[2:]]
    if not selected or mode not in ('fetch', 'run', 'review'):
        raise SystemExit('Usage: ./repro.py {fetch|run|review} [role ...]')
    if mode == 'fetch':
        ASSETS.mkdir(exist_ok=True)
        fetch_runner()
        run_parallel(fetch, selected, 5)
    else:
        (ROOT / 'runs-review' if mode == 'review' else RUNS).mkdir(exist_ok=True)
        run_parallel(lambda model: run(model, reviewed=mode == 'review'), selected, 3)
