
import cv2, numpy as np, os, json
from typing import List, Dict, Tuple

GRID_ROWS = 5
GRID_COLS = 20
BUBBLE_RADIUS = 12
H_MARGIN = 120
V_MARGIN = 100
X_GAP = 36
Y_GAP = 36

def load_image(path:str):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(path)
    return img

def get_bubble_centers():
    centers = []
    for r in range(GRID_ROWS):
        row_centers = []
        for c in range(GRID_COLS):
            cx = H_MARGIN + c * X_GAP
            cy = V_MARGIN + r * Y_GAP
            row_centers.append((cx, cy))
        centers.append(row_centers)
    return centers

def detect_filled_bubble(img:np.ndarray, center:Tuple[int,int], radius:int=BUBBLE_RADIUS)->bool:
    x,y = center
    r = radius
    h,w = img.shape
    x1 = max(0,x-r); x2 = min(w,x+r)
    y1 = max(0,y-r); y2 = min(h,y+r)
    roi = img[y1:y2, x1:x2]
    if roi.size == 0:
        return False
    _,th = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    filled_ratio = (th>0).sum() / th.size
    return filled_ratio > 0.35

def evaluate_sheet(path:str, answer_key:List[List[int]], student_id:str=None)->Dict:
    img = load_image(path)
    centers = get_bubble_centers()
    answers = []
    per_subject_scores = {}
    total_correct = 0
    total_q = GRID_ROWS * GRID_COLS
    for r in range(GRID_ROWS):
        row_answers = []
        correct_in_row = 0
        for c in range(GRID_COLS):
            filled = detect_filled_bubble(img, centers[r][c])
            row_answers.append(1 if filled else 0)
            if filled and answer_key[r][c] == 1:
                correct_in_row += 1
            if not filled and answer_key[r][c] == 0:
                correct_in_row += 1
        score = int(round((correct_in_row/GRID_COLS) * 20))
        per_subject_scores[f"subject_{r+1}"] = score
        total_correct += correct_in_row
        answers.append(row_answers)
    total_score = int(round((total_correct/total_q) * 100))
    result = {
        "student_id": student_id or os.path.basename(path),
        "answers": answers,
        "per_subject_scores": per_subject_scores,
        "total_score": total_score,
        "confidence": "high",
        "flags": []
    }
    return result
