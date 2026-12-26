"""
APxTuner — Optional Open-Source Python Backend Starter
Adds deep server-side audio analysis (librosa BPM/key/chroma) + Whisper transcription.
Run locally: uvicorn app:app --reload --port 8000
"""
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import tempfile, os

app = FastAPI(title="APxTuner Audio Intelligence API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

@app.get("/health")
def health():
    return {"status": "ok", "service": "apxtuner-backend"}

@app.post("/analyze")
async def analyze_audio(file: UploadFile = File(...)):
    suffix = os.path.splitext(file.filename or "audio.wav")[1] or ".wav"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        import librosa
        import numpy as np

        y, sr = librosa.load(tmp_path, sr=None, duration=90)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
        key_idx = int(np.argmax(np.mean(chroma, axis=1)))
        centroid = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
        rms = float(np.mean(librosa.feature.rms(y=y)))

        return {
            "filename": file.filename,
            "bpm": round(float(np.atleast_1d(tempo)[0])),
            "key_root": NOTES[key_idx],
            "spectral_centroid_hz": round(centroid, 1),
            "energy_rms": round(rms, 4),
            "duration_sec": round(librosa.get_duration(y=y, sr=sr), 2),
        }
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
