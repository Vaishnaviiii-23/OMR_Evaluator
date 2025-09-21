
# Automated OMR Evaluation & Scoring System (Ready-to-run)

This lightweight OMR project is a minimal, runnable implementation of the OMR evaluation pipeline described in your PDF. It includes:
- Synthetic sample OMR sheets (so you can test immediately)
- A simple OMR core using OpenCV that detects filled bubbles at known positions
- Streamlit UI for uploading images and viewing results
- Tests (pytest) and a script to compute error rate vs provided ground-truth
- `run.sh` to start the Streamlit UI

## Quick start (Linux / Mac)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
./run.sh
```
Open http://localhost:8501 in your browser.
