"""External Piper CPU TTS baseline. Never uses the experimental oracle vocoder."""
import time
START=time.perf_counter()
import json,pathlib,wave,hashlib,platform,os,statistics,importlib.metadata
import numpy as np
import onnxruntime as ort
from piper import PiperVoice,SynthesisConfig
from piper.config import PiperConfig
ROOT=pathlib.Path(__file__).resolve().parent
PRIVATE=ROOT/'private'
TEXT='Im Arbeitsraum ist ein neuer Beitrag angekommen. Möchtest du ihn hören?'
MODEL=PRIVATE/'base_e961.onnx'
ort.set_seed(42)
np.random.seed(42)
opts=ort.SessionOptions();opts.intra_op_num_threads=2;opts.inter_op_num_threads=1
before_load=time.perf_counter()
voice=PiperVoice(session=ort.InferenceSession(str(MODEL),sess_options=opts,providers=['CPUExecutionProvider']),config=PiperConfig.from_dict(json.loads((PRIVATE/'base_e961.onnx.json').read_text())))
load_seconds=time.perf_counter()-before_load
rows=[]
for i in range(6):
 out=ROOT/('tts_de_thorsten.wav' if i==1 else f'private/run_{i}.wav')
 t=time.perf_counter()
 with wave.open(str(out),'wb') as w:voice.synthesize_wav(TEXT,w,SynthesisConfig(length_scale=.85,volume=.8))
 elapsed=time.perf_counter()-t
 with wave.open(str(out),'rb') as w:
  rate=w.getframerate();n=w.getnframes();duration=n/rate;a=np.frombuffer(w.readframes(n),dtype='<i2').astype(float)/32768
 rows.append(dict(run=i,state='first_synthesis' if i==0 else 'warm',synthesis_seconds=elapsed,audio_seconds=duration,rtf=elapsed/duration,sample_rate=rate,peak=float(np.abs(a).max()),rms=float(np.sqrt(np.mean(a*a))),sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 if i==0:cold_seconds=time.perf_counter()-START
result=dict(text=TEXT,model_repo='Thorsten-Voice/Piper-Base',model_revision='41fb90aa991fc17c903b7db72a450c297130811d',model_file='onnx/base_e961.onnx',model_sha256=hashlib.sha256(MODEL.read_bytes()).hexdigest(),code_tag='v1.4.2',code_commit='d6975e21a440c0d8b6e5fb7c41027409af13d44d',providers=voice.session.get_providers(),threads=dict(intra_op=2,inter_op=1),python=platform.python_version(),platform=platform.platform(),cpu_model=next((l.split(':',1)[1].strip() for l in pathlib.Path('/proc/cpuinfo').read_text().splitlines() if l.startswith('model name')),''),cpu_count=os.cpu_count(),packages={x:importlib.metadata.version(x) for x in ['piper-tts','onnxruntime','numpy']},model_load_seconds=load_seconds,cold_from_python_script_entry_seconds=cold_seconds,cold_rtf=cold_seconds/rows[0]['audio_seconds'],warm_median_rtf=statistics.median(x['rtf'] for x in rows[1:]),runs=rows,notes=['Downloads excluded; models fully local before all timing.','Cold means fresh Python process/model, OS filesystem caches not dropped; timer starts at script entry, excludes interpreter startup.','Warm means same loaded ONNX session, repeated sentence; 5 runs, no network.','RTF=wall seconds/audio seconds; lower is faster.','Only CPUExecutionProvider. External Piper/VITS/ONNX, not own vocoder; no training here.','Audio not human-listened in this execution. No MOS or intelligibility claim.'])
(ROOT/'metrics.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(result,indent=2,ensure_ascii=False))
