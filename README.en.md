# Monthly performance · Excel

[Download ZIP](https://github.com/davron-davronov/monthly-sales-excel/archive/refs/heads/main.zip) · [Dataset](data/Global_Superstore2.csv) · [Source](data/SOURCE.md)

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Profit rose from 406,935 in 2013 to 504,166 in 2014, while margin fell from 11.95% to 11.73%. Annual margin uses total profit divided by total sales. Currency is unspecified.

![Overview](reports/chart1.png)

## Run

Extract the ZIP first. The source CSV is included. On Windows with Python 3.10, double-click run.bat. It creates a virtual environment, installs dependencies and runs the analysis and tests. Internet access is required for package installation. Alternatively, from the project directory in a Python 3.10 virtual environment:

```sh
python -m pip install -r requirements.txt
python run.py
```

Results are in reports/. PDF and Excel files are snapshots. To use the optional notebook, install JupyterLab separately.
