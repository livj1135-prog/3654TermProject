# World Soccer Statistics and Transfer Analytics

## Folder Setup

Download the repository and extract the compressed CSV files into a folder named `data`. Make sure the files are organized as follows:

```text
Project Folder/
    backend.py
    statistical_analysis.py
    3654TermProject.py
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

## Running the Application

Open the project folder in PyCharm and run the Python files in the following order:

1. **backend.py** – Loads and processes the datasets.
2. **statistical_analysis.py** – Generates and saves the eight statistical graphs into the `assets` folder. Close each graph after it appears.
3. **3654TermProject.py** – Launches the interactive dashboard.

Once the frontend is running, open the following link in your browser:

## INSERT WORKING GCP DOCKER LINK HERE

Make sure the working directory is set to the project folder when running all three files. If the graphs are already in the `assets` folder, you can skip Step 2.
