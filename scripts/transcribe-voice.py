# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["mlx-whisper", "av", "numpy"]
# ///
"""Transcribes voice and round video messages from a Telegram export on your Mac (Apple silicon). Nothing is uploaded.

uv run scripts/transcribe-voice.py <export folder> <voice.json> <language code> ["hint with names"]
Writes {file name: {"text", "sec", "doubt"}} and continues where it stopped. The model is downloaded once (about 1.6 GB).
"""
import json, pathlib, sys
import av, mlx_whisper, numpy as np

if len(sys.argv) < 4: sys.exit(__doc__)
MODEL = 'mlx-community/whisper-large-v3-turbo'
src, out, lang = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
hint = sys.argv[4] if len(sys.argv) > 4 else None

def load(f):
    rs = av.AudioResampler(format='flt', layout='mono', rate=16000)
    with av.open(str(f)) as c:
        parts = [r.to_ndarray().reshape(-1) for fr in c.decode(audio=0) for r in rs.resample(fr)]
        parts += [r.to_ndarray().reshape(-1) for r in rs.resample(None)]
    return np.concatenate(parts).astype(np.float32)

done = json.loads(out.read_text(encoding='utf-8')) if out.exists() else {}
files = [f for f in sorted([*src.glob('voice_messages/*.ogg'), *src.glob('round_video_messages/*.mp4')]) if f.name not in done]
for i, f in enumerate(files, 1):
    try: audio = load(f)
    except Exception as e: print('skipped', f.name, e, flush=True); continue
    r = mlx_whisper.transcribe(audio, path_or_hf_repo=MODEL, language=lang, initial_prompt=hint, condition_on_previous_text=False, verbose=None)
    seg = r['segments']
    doubt = not seg or min(s['avg_logprob'] for s in seg) < -0.8 or max(s['no_speech_prob'] for s in seg) > 0.6
    done[f.name] = {'text': r['text'].strip(), 'sec': round(len(audio) / 16000), 'doubt': bool(doubt)}
    if i % 20 == 0 or i == len(files):
        out.write_text(json.dumps(done, ensure_ascii=False, indent=0), encoding='utf-8'); print(i, 'of', len(files), flush=True)
