# CISC7204 — Unemployment and Consumption Growth

**Class C · Team 04** (identifier copied from the supplied notebook; confirm before submission)

**Research question:** Is higher unemployment associated with weaker nominal personal consumption expenditure (PCE) growth across U.S. states, and how does the pattern differ by period?

The main sample contains 50 states plus the District of Columbia, 2000–2024: **1,275 state-years**. The archive includes all four supplied raw datasets, one self-contained executed notebook, its HTML view, all 11 regenerated visuals, cleaned data, numerical outputs, variable definitions and a command-line reproduction runner. No additional raw download is required.

## 1. Contents

| Path | Purpose |
|---|---|
| `project_reproduction.ipynb` | Complete analysis with code, actual execution outputs, findings, limitations and Cairo five-question Markdown critiques |
| `project_reproduction.html` | Offline browser view of the executed notebook; plots embedded |
| `reproduce.py` | Execute all code cells without opening Jupyter; save notebook outputs; optional HTML export |
| `requirements.txt` | Supported package ranges and JupyterLab UI dependency |
| `environment-tested.txt` | Exact analysis-package versions used in verification |
| `datasets/` | Four unchanged source files |
| `datasets/processed/` | Main panel, annualised complete-month panel, national-context table |
| `figures/` | Eleven regenerated PNG charts, including two annual unemployment maps |
| `results/` | Statistical summary JSON, OLS text output, grouped correlations, period estimates, monthly coverage and execution evidence |
| `assets/usa_110m.json` | Bundled low-resolution boundary geometry for offline maps |
| `DATASETS.md`, `CODEBOOK.md` | Data provenance, observed file coverage, definitions, cleaning and figure catalogue |
| `GITHUB_URL.txt` | Public repository address and upload status |
| `SUBMISSION_CHECKLIST_zh.md` | Requirements audit, remaining actions and course submission reminders |
| `SHA256SUMS.txt` | File-integrity checksums (before rerunning generated outputs) |

The previous archive duplicated its raw datasets at the top level and under `datasets/`. This package keeps one canonical unchanged copy in `datasets/`.

## 2. Installation and test run

Tested with **Python 3.12**. Extract the ZIP first; do not run inside a compressed-folder preview. Open a terminal in this project's extracted folder.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe reproduce.py --html
```

Using the environment's Python directly avoids PowerShell activation-policy issues. If `py -3.12` is unavailable, install Python 3.12 or use the corresponding `python` command.

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproduce.py --html
```

The reproduction command runs every plain-Python code cell in order and saves real stdout and Matplotlib displays into the notebook. It stops on any exception or failed assertion. It also regenerates all CSV/JSON tables, 11 PNG figures and the offline HTML export. This runner uses in-process execution; it does not need notebook-server sockets. Installing dependencies requires internet; analysis afterwards reads local data and local geometry only. Figure rendering may take a few minutes.

### Interactive Jupyter alternative

```bash
python -m jupyterlab
```

Use the virtual environment's Python (on Windows: `.\.venv\Scripts\python.exe -m jupyterlab`; on macOS/Linux: `.venv/bin/python -m jupyterlab`). Open `project_reproduction.ipynb`, choose its Python kernel, then **Restart Kernel and Run All Cells**. Set the working directory to the project root. All notebook cells are plain Python, so this performs the same computations as the tested runner. The interactive server itself was not tested in the execution environment.

## 3. Expected outputs and verification

Successful execution ends with **ALL CHECKS PASSED** and a completed-code-cell count. Key checks reproduce the supplied original estimates:

| Quantity | Rounded value |
|---|---:|
| Main-panel rows | 1,275 |
| Regions / years | 51 / 25 |
| Pearson r | −0.4543 |
| Spearman rho | −0.4635 |
| Pooled OLS slope | −0.6403 |
| R² | 0.2063 |
| Negative within-state correlations | 51 / 51 |

`PCE_Growth = 100 × (ln PCE_t − ln PCE_(t−1))`. The included **1999** PCE values provide the baseline for 2000, so all 1,275 growth values exist. `Unemp_Change` has 51 missing values for 2000 because the analysis unemployment panel starts in 2000.

The original row bootstrap and unrestricted permutation calculations reproduce exploratory results but assume independent/exchangeable observations. This panel has repeated states and common year shocks, so their uncertainty claims require caution. A two-way clustered OLS sensitivity result is separately exported. Point estimates describe association, not causality. Nominal spending growth is not spending level, real spending or per-capita spending.

## 4. Data and source caveats

See `DATASETS.md` for the exact snapshots and links. Annual source rows in the supplied BLS workbook stop at **2024**, despite its heading mentioning 2025. The monthly workbook includes only **11 months in 2025** and **8 months in 2026**; incomplete state-years are excluded. Monthly seasonally adjusted averages and the supplied annual table are distinct measures and are not silently substituted for each other. Annual maps use the annual table.

The national credit-card delinquency measure has no state breakdown. The comparison unemployment line is an **unweighted state mean**, not the official national unemployment rate.

## 5. Public GitHub repository

**Repository:** [https://github.com/YangYi-ming/cisc7204-Class_C-Team_04](https://github.com/YangYi-ming/cisc7204-Class_C-Team_04). The repository was confirmed public on 2026-11-29. At that check, GitHub reported that it contained no files. Upload the project contents before submission and verify that the repository shows them.

Upload the extracted project contents to the team repository, retain the raw data and Notebook outputs, and verify the repository can be viewed without signing in. Do not upload a local virtual environment, caches or credentials. Only upload the ZIP itself if the course separately requires it in GitHub.

## 6. Course submission reminders (from the supplied screenshots)

The named ZIP must extract into one containing project folder. For the identifier in the supplied notebook, the course filename is `cisc7204-Class_C-Team_04-FinalProjectArchive.zip`. Confirm Team 04 first.

The screenshot states the deadline as **2026-12-05, 11:00 pm**; it does not show a timezone, so check the course site's timezone. Each team member must individually submit the same team archive to their **HOME Class C UMMoodle** site, select the group under their own name, and avoid the main CISC7204 site. Packaging this archive does not submit it to Moodle.

A separately referenced 16-page PDF report and additional notebooks were absent from the input. They are not fabricated here. Check separate assignment requirements if such files are expected elsewhere.
