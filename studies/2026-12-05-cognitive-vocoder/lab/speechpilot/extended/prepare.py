"""Fetch pinned, hash-checked audio and produce mono 16-kHz signed little-endian PCM."""
import concurrent.futures, csv, hashlib, json, pathlib, subprocess, urllib.request
from urllib.parse import urlencode
root = pathlib.Path(__file__).resolve().parent
rev = "2b61b98fa8f99abd1ce1587b4bf413d6ebc217d5"
# Once all pinned files exist, no metadata service or network is required.
manifest = root / "manifest.tsv"
if manifest.exists():
    with manifest.open() as stream:
        expected = list(csv.DictReader(stream, delimiter="\t"))
    def intact(row):
        for suffix, key in ((".wav", "wav_sha256"), (".pcm", "pcm_sha256")):
            path = root / "data" / (row["index"] + suffix)
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != row[key]:
                return False
        return True
    if len(expected) == 300 and all(intact(row) for row in expected):
        print("Verified 300 WAVs and 300 PCM files from pinned manifest")
        raise SystemExit(0)
def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(url, timeout=45) as response:
                return response.read()
        except OSError:
            if i == 3: raise
params = dict(dataset="Thorsten-Voice/TV-44kHz-Full",config="TV-2022.10-Neutral",split="train",length=50)
def page(offset):
    return json.loads(get("https://datasets-server.huggingface.co/rows?" + urlencode(dict(params,offset=offset))))["rows"]
with concurrent.futures.ThreadPoolExecutor(6) as pages:
    rows = [r for group in pages.map(page, [100,600,1600,3600,6600,9600]) for r in group]
assert len(rows)==300
(root/"data").mkdir(exist_ok=True)
def prepare(item):
    i = item["row_idx"]; row = item["row"]; url = row["audio"][0]["src"]
    assert rev in url
    stem = f"{i:05d}"
    wav_cache = root/"data"/(stem+".wav")
    original = wav_cache.read_bytes() if wav_cache.exists() else get(url)
    wav = root/"data"/(stem+".wav"); wav.write_bytes(original)
    raw = root/"data"/(stem+".pcm")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(wav),"-ac","1","-ar","16000","-f","s16le",str(raw)],check=True)
    group = "test" if i%25 in (1,7,14,20) else "dev" if i%25 in (3,11,18) else "train"
    return [stem,group,row["id"],hashlib.sha256(original).hexdigest(),hashlib.sha256(raw.read_bytes()).hexdigest(),str(raw.stat().st_size//2),row["text"]]
with concurrent.futures.ThreadPoolExecutor(12) as pool: items=list(pool.map(prepare,rows))
out="index\tsplit\tid\twav_sha256\tpcm_sha256\tsamples\ttext\n"+"".join("\t".join(r)+"\n" for r in items)
manifest=root/"manifest.tsv"
if manifest.exists(): assert manifest.read_text()==out, "Manifest mismatch"
else: manifest.write_text(out)
