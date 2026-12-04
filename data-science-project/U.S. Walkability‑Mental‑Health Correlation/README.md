# Correlation Analysis Between Walkability Index and Residents' Mental Health
## Research Question
Do counties with higher walkability indexes in the United States have better overall mental health outcomes among residents?

## Dataset Sources & Licenses
1. EPA Walkability Index Dataset
Provider: U.S. Environmental Protection Agency (EPA)
Link: https://catalog.data.gov/dataset/walkability-index
License: Public domain data, free for research use with no copyright restrictions.

2. CDC PLACES Local Public Health Dataset (County-level, 2024 Release)
Provider: Centers for Disease Control and Prevention (CDC)
Link: https://catalog.data.gov/dataset/places-local-data-for-better-health-county-data-2024-release
License: Public open health dataset, permitted for academic analysis.

## Methods & Tools
I used Python, pandas, numpy and scipy for data cleaning. The original EPA dataset is at block-group geographic resolution; records are aggregated to county-level mean walkability values before merging with the county-level CDC public-health dataset using 5-digit FIPS codes. Pearson correlation tests are then performed. Matplotlib and seaborn were used to generate a scatter plot with a linear fit trendline and a hexbin density plot to visualize the relationship and data distribution.

## Key Findings
The average county walkability index is negatively correlated with the prevalence of frequent mental distress (Pearson r = -0.425, p = 8.02e-130). This indicates that higher walkability tends to correspond to lower rates of frequent mental distress. The scatter plot and density plot effectively illustrate this significant downward trend.

## Limitations
This analysis only describes the county-level sample used in this study. The observed correlation does not imply causation. Confounding variables such as household income and education level are not controlled for, so findings cannot be generalized to all populations.

## Reproduction Instructions
1. Install dependencies: `pip install -r requirements.txt` (or `pip install pandas numpy scipy matplotlib seaborn`)
2. Download the two CSV datasets and place them into `./datasets/`
3. Adjust file paths in the script accordingly
4. Run `walkability_project.ipynb`
5. Generated figures and summary outputs will be saved to the `./output` folder

## Project Note
This work originates from Assignment 1: individual preliminary project proposal for CISC7204.
This topic was **not selected for the later group-based course assignment**. The codes and documents are archived here as my personal independent data-science practice project.

## conclusions
The analysis reveals a statistically significant negative correlation between county walkability index and mental distress prevalence (Pearson r = -0.425, p < 0.001). Counties with higher walkability scores generally report a lower share of residents experiencing frequent mental distress.