# deathlyhallowwsss-square-one
Chess Elo rating prediction using machine learning and chess-specific feature engineering | IITG.ai Square One
# IITG.ai Square One — Chess Elo Prediction

## Candidate Details

- **Name:** Shreya Kshirsagar
- **IITG Roll Number:** 260103101

## Task 1 — Chess Player Rating Prediction

### Objective

Estimate the Elo ratings of both players from recorded
chess games using move sequences and game metadata.

### Data Preparation

The original training dataset contained 144,134 records.
After duplicate consolidation and rating sanitization,
141,921 eligible games were retained for modelling.

The preprocessing pipeline includes:

- Normalization of game results and time controls
- Identification and handling of invalid ratings
- Reconstruction of move counts from UCI sequences
- Consolidation of duplicate game records
- Validation of move sequences through board reconstruction

### Feature Engineering

A total of 168 features were engineered using game metadata
and chess move sequences.

| Feature Group | Count |
|---|---:|
| Chess behaviour, material and game phases | 47 |
| Game metadata | 9 |
| Opening move coordinates | 48 |
| Tactical exposure and exchanges | 24 |
| Opening familiarity | 12 |
| Conditional move surprisal | 10 |
| Tactical opportunities | 18 |
| **Total** | **168** |

### Modelling Approach

Multiple regression approaches were evaluated, including
linear regression, histogram gradient boosting, TF-IDF
with Ridge regression and CatBoost.

The final ensemble combines three CatBoost regressors
trained on White Elo, Black Elo and average game Elo.

The final prediction is calculated as:

    0.35 × White Elo prediction
    + 0.35 × Black Elo prediction
    + 0.30 × Game-average Elo prediction

Both players receive the resulting shared rating estimate.
This choice was motivated by the strong correlation between
opponent ratings and supported by validation experiments.

### Validation

An 80:20 group-aware split was constructed using complete
UCI move sequences to prevent identical sequences from
appearing in both partitions.

Opening frequency statistics were estimated using the
training partition during model development.

Mean Absolute Error (MAE) was used for model comparison.

### Results

| Model | Validation MAE |
|---|---:|
| Constant median baseline | 247.3304 |
| Linear regression | 203.6046 |
| Histogram gradient boosting | 193.8558 |
| Gradient boosting with tactical features | 179.2748 |
| CatBoost with tactical opportunities | 171.8578 |
| Final CatBoost ensemble | 169.7768 |

**Kaggle public leaderboard MAE:** 168.20213

The validation partition was also used for model selection
and hyperparameter tuning. Its score is therefore an
estimate of development performance.

### Repository Structure

- `task1/solution.ipynb` — Complete modelling workflow
- `task1/submission.csv` — Final selected predictions
- `task1/requirements.txt` — Python dependencies

### Reproduction

Python 3.11 was used for development.

Install the required dependencies from the repository root:

    python -m pip install -r task1/requirements.txt

Place the competition-provided files in the data directory:

    data/train.csv
    data/test.csv
    data/sample_submission.csv

Execute the notebook sequentially from the first cell.

The competition datasets are excluded from version control.
## Task 2 — Chess Bot

The optional chess bot implements Minimax search with
alpha-beta pruning, iterative deepening and a
time-controlled positional evaluation function.

The evaluation combines material balance, piece
centralization, pawn advancement and king safety.

The bot operates offline using python-chess.

Implementation details are available in
[Task 2 README](task2/README.md).