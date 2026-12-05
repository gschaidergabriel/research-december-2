"""Fetch pinned, hash-checked audio and produce mono 16-kHz signed little-endian PCM."""
import concurrent.futures, hashlib, json, pathlib, subprocess, urllib.request
from urllib.parse import urlencode
root = pathlib.Path(__file__).resolve().parent
rev = "2b61b98fa8f99abd1ce1587b4bf413d6ebc217d5"
def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(url, timeout=45) as response:
                return response.read()
        except OSError:
            if i == 3: raise
params = dict(dataset="Thorsten-Voice/TV-44kHz-Full",config="TV-2022.10-Neutral",split="train",offset=0,length=44)
rows = json.loads(get("https://datasets-server.huggingface.co/rows?" + urlencode(params)))["rows"]
(root/"data").mkdir(exist_ok=True)
def prepare(item):
    i = item["row_idx"]; row = item["row"]; url = row["audio"][0]["src"]
    assert rev in url
    stem = f"{i:02d}"; original = get(url)
    wav = root/"data"/(stem+".wav"); wav.write_bytes(original)
    raw = root/"data"/(stem+".pcm")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(wav),"-ac","1","-ar","16000","-f","s16le",str(raw)],check=True)
    group = "test" if i%11 in (1,7) else "dev" if i%11==3 else "train"
    return [stem,group,row["id"],hashlib.sha256(original).hexdigest(),hashlib.sha256(raw.read_bytes()).hexdigest(),str(raw.stat().st_size//2),row["text"]]
with concurrent.futures.ThreadPoolExecutor(8) as pool: items=list(pool.map(prepare,rows))
out="index\tsplit\tid\twav_sha256\tpcm_sha256\tsamples\ttext\n"+"".join("\t".join(r)+"\n" for r in items)
manifest=root/"manifest.tsv"
if manifest.exists(): assert manifest.read_text()==out, "Manifest mismatch"
else: manifest.write_text(out)
