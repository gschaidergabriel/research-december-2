"""Run three independent training jobs sequentially; freeze model choice before test access."""
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import random
import re
import shutil
import statistics
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
seeds = [1357911, 2468021, 3579137]
exe = str(Path(sys.argv[1]).resolve()) if len(sys.argv)>1 else str(ROOT/"target/release/speechpilot")

def run(args, output):
    with open(output,"w") as f: subprocess.run([exe,*args],stdout=f,check=True)
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def normalize(text):
    return " ".join("".join(ch if ch.isalnum() else " " for ch in unicodedata.normalize("NFKC",text).casefold()).split())
def nearest_rank(values,p):
    return sorted(values)[max(0,math.ceil(len(values)*p)-1)]

with open("manifest.tsv") as f: rows=list(csv.DictReader(f,delimiter="\t"))
for key in ["id","wav_sha256","pcm_sha256"]:
    assert len({r[key] for r in rows})==len(rows),f"duplicate {key}"
seen={}
for r in rows:
    text=normalize(r["text"])
    if text in seen and r["split"]!=seen[text]: raise RuntimeError("Text collision between partitions: "+text)
    seen[text]=r["split"]
partitions={}
for name in ("train","dev","test"):
    subset=[r for r in rows if r["split"]==name]
    ordered="".join(f"{r['index']}\t{r['id']}\t{r['pcm_sha256']}\n" for r in subset)
    partitions[name]={"clips":len(subset),"seconds":sum(int(r["samples"]) for r in subset)/16000,"split_sha256":hashlib.sha256(ordered.encode()).hexdigest()}
summary={"manifest_sha256":sha("manifest.tsv"),"partitions":partitions,"unique_normalized_texts":len(seen),"seeds":{}}
for seed in seeds:
    print(f"Training seed {seed}",flush=True)
    run(["train",str(seed)],f"training-{seed}.log")
    loss,step=Path(f"dev-{seed}.txt").read_text().split()
    summary["seeds"][seed]={"best_dev_loss":float(loss),"best_step":int(step),"model_sha256":sha(f"model-{seed}.f64le")}
selected=min(seeds,key=lambda s:summary["seeds"][s]["best_dev_loss"])
summary["selected_seed"]=selected
Path("selection.json").write_text(json.dumps(summary,indent=2)+"\n")
# Evaluation occurs only after model selection. Evaluate selected seed last to retain its WAVs.
for seed in [s for s in seeds if s!=selected]+[selected]:
    shutil.copyfile(f"model-{seed}.f64le","model.f64le")
    run(["eval"],f"evaluation-{seed}.log")
    log=Path(f"evaluation-{seed}.log").read_text()
    clips=[]
    for line in log.splitlines():
        if re.match(r"^\d+ ",line):
            fields=line.split()
            clips.append(dict(index=fields[0],frames=int(fields[1]),base_head=float(fields[2]),fit_head=float(fields[3]),base_wave=float(fields[4]),fit_wave=float(fields[5])))
    assert len(clips)==partitions["test"]["clips"]
    with open(f"utterances-{seed}.tsv","w") as f:
        w=csv.DictWriter(f,clips[0].keys(),delimiter="\t");w.writeheader();w.writerows(clips)
    gain=[c["base_wave"]-c["fit_wave"] for c in clips]
    rng=random.Random(482763)
    boots=[statistics.mean(rng.choices(gain,k=len(gain))) for _ in range(10000)]
    pooled=json.loads(re.search(r"pooled_db (\[.*?\])",log)[1])
    summary["seeds"][seed].update(pooled_db=pooled,mean_sentence_gain_db=statistics.mean(gain),median_sentence_gain_db=statistics.median(gain),improved_sentences=sum(x>0 for x in gain),mean_gain_ci95_sentence_bootstrap=[nearest_rank(boots,.025),nearest_rank(boots,.975)])
run(["bench"],"timings.log")
times=[tuple(map(float,x.split())) for x in Path("timings.log").read_text().splitlines() if re.match(r"^\d+\t",x)]
assert len(times)==21
summary["timings"]={f"{key}_p{int(p*100)}":nearest_rank([r[i] for r in times],p) for i,key in ((1,"seconds"),(2,"rtf")) for p in (.5,.95)}
subprocess.run([exe,"synth","model.f64le","heldout.features","reload.wav"],check=True)
assert sha("reload.wav")==sha("synthesis.wav")
Path("summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
