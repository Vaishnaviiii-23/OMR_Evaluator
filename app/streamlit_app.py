import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import streamlit as st
from omr.core import evaluate_sheet
import tempfile
from PIL import Image
import json

# -------------------------------
# Load hackathon answer key
# -------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Adjust to your Excel filename
key_filename = "key.xlsx"
key_path = os.path.join(BASE_DIR, "sample_data", key_filename)

if not os.path.exists(key_path):
    st.error(f"Cannot find Excel key file at {key_path}")
    st.stop()

key_df = pd.read_excel(key_path)
key_df.columns = key_df.columns.str.strip()  # remove leading/trailing spaces

# Columns representing subjects/skills
answer_columns = ['Python', 'EDA', 'SQL', 'POWER BI', 'Satistics']

# -------------------------------
# Helper function to parse a cell into 0/1 for options A-D
# -------------------------------
def parse_cell(cell):
    """
    Converts a cell like '1 - a', '16 - a,b,c,d', or '81. a' to [0/1, 0/1, 0/1, 0/1]
    """
    if pd.isna(cell):
        return [0, 0, 0, 0]
    cell = str(cell).strip().lower()
    if '-' in cell:
        letters = cell.split('-')[1].strip()
    elif '.' in cell:
        letters = cell.split('.')[1].strip()
    else:
        letters = cell
    letters = [l.strip() for l in letters.split(',')]
    return [1 if opt in letters else 0 for opt in ['a','b','c','d']]

# -------------------------------
# Convert Excel key to 2D answer arrays
# -------------------------------
answer_key = {}
for idx, row in key_df.iterrows():
    sheet_id = f"sheet_{idx}"  # temporary ID, can replace with StudentID if available
    answers_2d = [parse_cell(row[col]) for col in answer_columns]
    answer_key[sheet_id] = answers_2d

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="OMR Evaluator", layout="wide")
st.title("Automated OMR Evaluation & Scoring System — Hackathon Edition")

st.sidebar.header("Actions")
uploaded = st.sidebar.file_uploader("Upload OMR image (PNG/JPG)", type=["png", "jpg", "jpeg"])

if uploaded is not None:
    # Save uploaded file temporarily
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    tfile.write(uploaded.getbuffer())
    tfile.close()
    st.sidebar.success("Saved uploaded file.")

    # Show preview
    st.header("Preview")
    st.image(Image.open(tfile.name), use_container_width=True)

    # Evaluate uploaded sheet
    if st.button("Evaluate"):
        sheet_id = list(answer_key.keys())[0]  # Use first row; map to StudentID if available

        try:
            result = evaluate_sheet(tfile.name, answer_key[sheet_id])
        except IndexError as e:
            st.error(
                f"Error evaluating sheet: {e}\n"
                "Make sure your uploaded OMR sheet layout matches the answer key."
            )
        else:
            st.success(f"Total score: {result['total_score']}")
            st.json(result)

            st.header("Per-subject scores")
            st.table(pd.DataFrame([result['per_subject_scores']]))

            # Save JSON results
            os.makedirs("results", exist_ok=True)
            outpath = os.path.join("results", result['student_id'] + ".json")
            with open(outpath, "w") as f:
                json.dump(result, f, indent=2)
            st.info(f"Saved JSON result to {outpath}")

else:
    st.info("Upload a sheet to evaluate.")
