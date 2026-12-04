"""Grain morphology of the five classes (Section IV-G, Appendix E of the manuscript).
Usage: python grain_morphology.py /path/to/image_Dataset  out.csv
Segments each grain by Otsu thresholding, measures the minimum-area rectangle (length, width, ratio), area, solidity
and mean colour, and writes one row per image. Then computes pairwise AUCs and a 5-fold gradient-boosting reference."""
import sys, glob, os, itertools, numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.metrics import roc_auc_score
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict
sys.path.insert(0, os.path.dirname(__file__)); import morph
CL = ['Arborio', 'Basmati', 'Ipsala', 'Jasmine', 'Karacadag']
root, out = sys.argv[1], sys.argv[2]
rows = []
for c in CL:
    fs = sorted(glob.glob(f'{root}/{c}/*'))
    r = Parallel(n_jobs=2, batch_size=200)(delayed(morph.feat)(f) for f in fs)
    rows += [(c, os.path.basename(f)) + (x if x else (np.nan,) * 8) for f, x in zip(fs, r)]
df = pd.DataFrame(rows, columns=['class', 'file', 'lw', 'L', 'W', 'area', 'solidity', 'R', 'G', 'B']); df.to_csv(out, index=False)
for a, b in itertools.combinations(CL, 2):
    A, B = df[df['class'] == a], df[df['class'] == b]; y = np.r_[np.ones(len(A)), np.zeros(len(B))]
    au = roc_auc_score(y, np.r_[A.lw, B.lw]); print(a, b, 'AUC ratio', round(max(au, 1 - au), 4))
X = df[['lw', 'L', 'W', 'area', 'solidity', 'R', 'G', 'B']].values; y = df['class'].map({c: i for i, c in enumerate(CL)}).values
p = cross_val_predict(HistGradientBoostingClassifier(max_iter=150, random_state=0), X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0))
print('5-fold accuracy', round((p == y).mean() * 100, 2))
