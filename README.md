# roc-threshold-sweep

Count binary classification outcomes at a chosen score threshold and calculate F1.

## Python API

```python
from roc_threshold_sweep import solve
metrics = solve(labels, scores, threshold)
```

`labels` are 0/1 targets, `scores` are numeric positive-class scores, and predicted positives use `score >= threshold`. The returned dictionary contains `tp`, `fp`, `fn`, and `f1`. This evaluates one threshold; it does not build a full ROC curve.

```python
from roc_threshold_sweep import solve
print(solve([1, 0, 1, 0], [0.9, 0.8, 0.4, 0.2], 0.5))
 # {'tp': 1, 'fp': 1, 'fn': 1, 'f1': 0.5}
```

Labels and scores must be paired and nonempty.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
