# matrix-rank

Estimate the numerical rank of a rectangular matrix using row reduction.

## Python API

```python
from matrix_rank import solve
rank = solve(A, tol=1e-10)
```

`A` is a nonempty rectangular numeric matrix. `tol` is a positive absolute pivot tolerance. The return value is the number of pivots retained after elimination.

```python
from matrix_rank import solve
print(solve([[1, 2], [2, 4]]))  # 1
```

Rank can depend on scaling and tolerance for near-dependent data. Choose a tolerance appropriate to the magnitude and precision of your matrix.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
