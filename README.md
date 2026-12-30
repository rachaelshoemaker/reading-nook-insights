# Reading Nook Insights

A Python data analysis project that explores a sample book collection using data analysis, statistics, and visualization.

## Project Overview

Reading Nook Insights analyzes book collection data to identify reading trends, summarize collection statistics, and generate visual reports.

The project uses Python and Pandas to process book information and Matplotlib to create visualizations.

## Features

- Calculates the total number of books in the collection.
- Calculates the average book length.
- Groups books by reading status.
- Identifies the most frequently listed authors.
- Generates bar charts to visualize reading statistics.
- Creates an automated text-based analysis report.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV
- Git and GitHub

## Project Structure

```text
reading-nook-insights/
│
├── data/
│   └── books.csv
│
├── charts/
│   ├── books_by_status.png
│   └── top_authors.png
│
├── analysis.py
├── reading_report.txt
└── README.md
```

## Visualizations

### Books by Reading Status

![Books by Reading Status](charts/books_by_status.png)

### Top Five Authors

![Top Five Authors](charts/top_authors.png)

## How to Run

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
python -m pip install pandas matplotlib
```

3. Run the analysis:

```bash
python analysis.py
```

4. View the generated charts in the `charts` folder and the written report in `reading_report.txt`.

## What I Learned

Through this project, I practiced:

- Reading and processing CSV data with Pandas.
- Using data aggregation and summary statistics.
- Creating data visualizations with Matplotlib.
- Automating report generation with Python.
- Organizing and documenting a Python project using GitHub.

## Future Improvements

- Expand the dataset with additional book information.
- Analyze genres and reading trends.
- Add more visualization types.
- Create an interactive dashboard.

