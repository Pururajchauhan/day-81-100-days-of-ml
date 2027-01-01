"""
Day 81: Learning Curves
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np

rng = np.random.default_rng(81)
y_true = np.array([1] * 30 + [0] * 70)
y_pred = y_true.copy()
flip = rng.choice(100, 14, replace=False)   # 14 random mistakes
y_pred[flip] = 1 - y_pred[flip]

tp = int(((y_pred == 1) & (y_true == 1)).sum()); fp = int(((y_pred == 1) & (y_true == 0)).sum())
fn = int(((y_pred == 0) & (y_true == 1)).sum()); tn = int(((y_pred == 0) & (y_true == 0)).sum())
precision = tp / (tp + fp); recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)

print("Topic: Learning Curves")
print(f"TP={tp} FP={fp} FN={fn} TN={tn}")
print(f"Accuracy={(tp + tn) / 100:.3f} Precision={precision:.3f} "
      f"Recall={recall:.3f} F1={f1:.3f}")
print("Baseline (always predict 0) accuracy:", 0.70)
