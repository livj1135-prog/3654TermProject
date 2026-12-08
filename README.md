# World Soccer Statistics and Transfer Analytics

**CMDA 3654 – Data Visualization Final Project**

This project analyzes professional soccer player performance, transfer spending, historical market valuations, and relationships between player statistics and market value using an interactive Dash application.

## 1. Downloading and Organizing the Files

Download or clone the GitHub repository. Extract the compressed CSV files into a folder named `data`.

Make sure the project folder is organized as follows:

```
Project Folder/
    3654TermProject.py
    backend.py
    statistical_analysis.py
    README.md
    data/
        appearances.csv
        clubs.csv
        player_valuations.csv
        players.csv
        transfers.csv
    assets/
        correlation.png
        pca.png
        clustering.png
        lda.png
        regression.png
        svd.png
        outliers.png
        hypothesis.png
```

The `data` and `assets` folders must be located in the same directory as the three Python files.

## 2. Installing Required Packages

Install the required Python packages by running the following command in the terminal:

```
pip install numpy pandas matplotlib seaborn scipy scikit-learn statsmodels plotly dash dash-bootstrap-components
```

## 3. Running the Project

Make sure the working directory is set to the project folder before running the files.

**Step 1: Run the backend**

```
python backend.py
```

This loads, cleans, merges, and processes the CSV datasets. This step is optional but can be used to verify that the datasets are loaded correctly.

**Step 2: Run the statistical analysis**

```
python statistical_analysis.py
```

This performs the statistical analyses and saves all eight graphs into the `assets` folder. Close each graph window after viewing it to allow the program to continue.

If all eight graphs are already included in the `assets` folder, this step can be skipped.

**Step 3: Run the frontend**

```
python 3654TermProject.py
```

Open the following URL in a web browser:

http://127.0.0.1:8050/

## 4. Dashboard Features

- Overview
- Player Statistics
- Transfers
- Historical Markets
- Player Evaluations
- Statistical Analysis

## 5. Statistical Methods

- Correlation Analysis
- Principal Component Analysis (PCA)
- K-Means Clustering
- Linear Discriminant Analysis (LDA)
- Linear Regression
- Singular Value Decomposition (SVD)
- Outlier Detection and Removal
- Hypothesis Testing (T-Test and F-Test)

## 6. Important Notes

- Do not change the names of the CSV files or PNG files.
- Make sure the `assets` folder exists before running the statistical analysis.
- All file paths are relative, so no computer-specific file path changes are necessary.
- The backend is automatically imported when running the frontend or statistical analysis.

## Data Source

Transfermarkt Dataset:

https://github.com/dcaribou/transfermarkt-datasets
