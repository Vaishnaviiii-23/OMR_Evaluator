
import glob
from omr.core import evaluate_sheet
from sample_data.ground_truth import load_answer_key_binary
def test_sample_evaluation():
    key = load_answer_key_binary('sample_data')
    imgs = sorted(glob.glob('sample_data/sheet_*.png'))
    assert len(imgs) > 0
    res = evaluate_sheet(imgs[0], key, student_id='test_student')
    assert 'total_score' in res and 'per_subject_scores' in res
    assert 0 <= res['total_score'] <= 100
