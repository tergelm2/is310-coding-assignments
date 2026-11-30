# pandas-eda: Exploring the Top 500 Greatest Novels

This folder has my notebook for the IS310 Exploring and Visualizing Culture assignment. I used the Top 500 Greatest Novels dataset from the Responsible Datasets in Context project (Anna Preus and Aashna Sheth) to do a basic exploratory data analysis and make a couple of interactive charts.

## What is in this folder

- novels.ipynb is the main notebook with the analysis, charts, and write-up.
- top-500-novels-metadata_2025-01-11.csv is the dataset.
- README.md is this overview.

## What the notebook covers

- A quick first look at the data using standard pandas summary steps.
- Category checks for author gender, original language, and genre.
- Missing-data checks, including the genre value "na" used as a placeholder.
- A genre bar chart that excludes the "na" placeholder values.
- A scatter plot comparing OCLC library holdings and Goodreads average rating, with legend-based highlighting by author gender.

## Running it

Open the notebook in VS Code, make sure pandas and Altair are installed, choose a Python kernel, and run the cells in order. Keep the CSV file in the same folder as the notebook so the file path still works.

## Notes

- The "na" genre entries are treated as missing labels, not as a real genre category, so they are excluded only from the genre bar chart.