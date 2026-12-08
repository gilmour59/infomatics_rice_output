# Rice final project implementation

The [analysis script](analyze.py) reproduces the evaluation described in the rice proposal. Install Python 3.12, NumPy 1.26.4, pandas 2.3.3, scikit-learn 1.7.2, and Matplotlib 3.10.7 in a virtual environment. Obtain approved coursework access to the historical panel from the data custodian.

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python analyze.py /authorized/path/historical_panel.csv --public /authorized/path/summary --controlled /authorized/path/review
```

Write **both** output directories outside the repository. The directory flags distinguish aggregate summaries from source-linked review outputs. Publication of derived evidence requires separate authorization. The manuscript, data dictionary, results, and review report are kept in the coursework workspace.
