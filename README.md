# APxTuner

Open-source, mobile-installable (PWA) music recording vault, pitch tuner, and AI arranger covering **Western musicals**, **Indian musicals (Ragas/Talas)**, and **contemporary songs**.

## Install on Phone
1. Upload this folder to **Netlify Drop** (`https://app.netlify.com/drop`) or **GitHub Pages** for an HTTPS link.
2. **Android (Chrome):** Open link → `⋮` → **Install app / Add to Home screen**.
3. **iPhone (Safari):** Open link → **Share** → **Add to Home Screen**.

## Optional Backend (`backend/app.py`)
```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

## License
MIT
