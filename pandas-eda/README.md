# pandas-eda: Exploring the Top 500 Greatest Novels
 
This folder has my notebook for the IS310 "Exploring and Visualizing Culture" homework. It loads the Top 500 Greatest Novels dataset from the Responsible Datasets in Context project (Anna Preus and Aashna Sheth), explores its structure and missing data with Pandas, and makes two interactive Altair charts.
 
## Files
 
- novels.ipynb: the notebook with the code, charts, and written analysis
- top-500-novels-metadata_2025-01-11.csv: the dataset
- README.md: this file
## What the notebook does
 
1. Loads the data into a Pandas DataFrame.
2. Explores it with head(), shape, info(), describe(), and value_counts().
3. Checks for missing data, including the placeholder value "na" in the genre column (221 novels), which Pandas does not count as missing.
4. Makes a bar chart of novels per genre and a scatter plot of publication year vs. rank colored by author gender. Both have hover tooltips.
5. Ends with a short Markdown summary of what I noticed.
## How to run it
 
1. In a terminal opened in this folder, create and activate a virtual environment: python -m venv .venv, then .venv\Scripts\activate (Windows).
2. Install the libraries: pip install pandas "altair[all]" ipykernel jupyter
3. Open novels.ipynb in VS Code (with the Python and Jupyter extensions) and select the .venv kernel.
4. Run all cells.
The CSV must stay in the same folder as the notebook, since the notebook reads it directly.
 
## Notes
 
- The "na" genre values are left out of the genre chart. This is an interpretive choice, so that chart only describes novels that have a genre label.
- The findings are descriptive only and were not tested for statistical significance.
 