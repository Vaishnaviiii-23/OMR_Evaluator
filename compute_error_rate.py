
import glob, json
from omr.core import evaluate_sheet
from sample_data.ground_truth import load_answer_key_binary
def compute_error(sample_dir='sample_data'):
    key = load_answer_key_binary(sample_dir)
    imgs = sorted(glob.glob(sample_dir + '/sheet_*.png'))
    total_answers = 0
    incorrect = 0
    for img in imgs:
        res = evaluate_sheet(img, key)
        jfile = img.replace('.png', '.json')
        with open(jfile) as f:
            ground = json.load(f)
        pred = [b for row in res['answers'] for b in row]
        true = [b for row in ground['answers'] for b in row]
        for p,t in zip(pred,true):
            total_answers += 1
            if p != t:
                incorrect += 1
    rate = incorrect/total_answers if total_answers else 0.0
    print(f"Total answers={total_answers}, incorrect={incorrect}, error_rate={rate:.6f}")
if __name__=='__main__':
    compute_error()
