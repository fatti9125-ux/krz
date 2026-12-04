"""Transcribe VO with word timestamps: python3 transcribe.py IN.mp3 OUT.json [max_seconds]"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]; lim = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
segs, info = m.transcribe(pcm, language="en", word_timestamps=True, vad_filter=False, beam_size=5)
res = []
for s in segs:
    res.append(dict(start=s.start, end=s.end, text=s.text.strip(), words=[dict(w=w.word, s=w.start, e=w.end) for w in s.words]))
    print(f"{s.start:7.2f} {s.end:7.2f} {s.text.strip()}", flush=True)
json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
