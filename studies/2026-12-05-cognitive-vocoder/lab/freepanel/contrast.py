#!/usr/bin/env python3
"""Run the predeclared paired A/B control using pinned local model assets."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import repro

ROOT = Path(__file__).resolve().parent
PROTOCOL_FILE = ROOT / 'ab-protocol.json'
protocol_digest = repro.sha256(PROTOCOL_FILE)
assert protocol_digest == (ROOT / 'ab-protocol.sha256').read_text().split()[0]
protocol = json.loads(PROTOCOL_FILE.read_text())
items = {item['role']: item for item in protocol['items']}
assert all(sorted(item['expected']) == ['A', 'B'] for item in items.values())

OUTPUT = ROOT / 'ab-results.json'
DETAILS = ROOT / 'runs-ab'
DETAILS.mkdir(exist_ok=True)

def run_pair(model):
    role = model['role']
    item = items[role]
    model_path = repro.ASSETS / model['file']
    if repro.sha256(model_path) != model['sha256']:
        raise ValueError(f'bad model hash for {role}')
    pair = []
    for number, expected in enumerate(item['expected'], start=1):
        a, b = (item['valid'], item['invalid']) if expected == 'A' else (item['invalid'], item['valid'])
        prompt = f"{protocol['instruction']}\nRequirement: {item['requirement']}\nA: {a}\nB: {b}"
        prompt_path = DETAILS / f'{role}-{number}.txt'
        prompt_path.write_text(prompt)
        args = [sys.executable, str(ROOT / 'local_only.py'), str(repro.RUNNER),
                '--offline', '--model', str(model_path), '--single-turn', '--conversation', '--jinja',
                '--simple-io', '--no-display-prompt', '--threads', '2', '--threads-batch', '2',
                '--n-gpu-layers', '0', '--ctx-size', '512', '--n-predict', '32',
                '--seed', '42', '--temp', '0', '--no-warmup', '--reasoning', 'off',
                '--color', 'off', '--file', str(prompt_path)]
        if role == 'Rust':
            args.extend(['--chat-template-file', str(ROOT / 'qwen3-no-thinking.jinja')])
        env = {'PATH': os.defpath, 'HOME': str(ROOT), 'LC_ALL': 'C.UTF-8', 'LLAMA_ARG_OFFLINE': '1'}
        started = time.perf_counter()
        result = subprocess.run(args, capture_output=True, text=True, input='', env=env, timeout=180)
        wall_seconds = round(time.perf_counter() - started, 4)
        (DETAILS / f'{role}-{number}.out').write_text(result.stdout)
        (DETAILS / f'{role}-{number}.err').write_text(result.stderr)
        answer = result.stdout.removesuffix('\n').strip()
        if answer.endswith('[end of text]'):
            answer = answer.removesuffix('[end of text]').strip()
        offline = 'socket() denied (EPERM)' in result.stderr
        conforming = result.returncode == 0 and offline and answer in ('A', 'B')
        pair.append(dict(order=number, expected=expected, choice=answer if conforming else None,
                         format_conforming=conforming, correct=conforming and answer == expected,
                         exit_code=result.returncode, socket_probe_denied_eperm=offline, wall_seconds=wall_seconds,
                         prompt_sha256=repro.sha256(prompt_path)))
    both = all(trial['correct'] for trial in pair)
    print(role, '|', [trial['choice'] for trial in pair], '|', item['expected'], '|', both, flush=True)
    (DETAILS / f'{role}.json').write_text(json.dumps(dict(role=role, both_correct=both, trials=pair))+'\n')

if __name__ == '__main__':
    assert {model['role'] for model in repro.MODELS} == set(items)
    repro.run_parallel(run_pair, repro.MODELS, 3)
    result = [json.loads((DETAILS / f"{model['role']}.json").read_text()) for model in repro.MODELS]
    all_trials = [trial for row in result for trial in row['trials']]
    payload = dict(protocol_sha256=protocol_digest, roles=len(result), trials=len(all_trials),
                   offline_exits_ok=sum(t['exit_code'] == 0 and t['socket_probe_denied_eperm'] for t in all_trials),
                   format_conforming=sum(t['format_conforming'] for t in all_trials),
                   individual_correct=sum(t['correct'] for t in all_trials),
                   both_correct=sum(row['both_correct'] for row in result),
                   naive_reference=protocol['naive_reference'], paired_results=result)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False)+'\n')
