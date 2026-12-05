"""Repeat the optimized single-threaded Rust executable in separate processes."""
import re
import statistics
import subprocess
from pathlib import Path
rows = []
for i in range(11):
    log = subprocess.check_output(["./speechpilot"], text=True)
    train = re.search(r"train_sec ([\d.]+)", log)[1]
    measured = re.search(r"infer_s ([\d.]+) audio_s ([\d.]+) rtf ([\d.]+)", log)
    rows.append([str(i+1),train,*measured.groups()])
Path("timings.tsv").write_text("run\ttrain_s\tinfer_s\taudio_s\trtf\n"+"".join("\t".join(r)+"\n" for r in rows))
print({col:statistics.median(float(r[i]) for r in rows) for i,col in ((1,"train_s"),(2,"infer_s"),(4,"rtf"))})
