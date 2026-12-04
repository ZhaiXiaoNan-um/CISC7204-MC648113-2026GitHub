## About Me
I am developing my skills in Python, data analysis and data visualization.
My projects focus on turning research questions into clear, reproducible analytical results.

## Technical Skills
- Python and pandas
- Data cleaning and exploratory data analysis
- Matplotlib, Seaborn and data visualization
- GitHub and project documentation

## Featured Project: Walkability Index and Resident Mental Health Correlation Analysis

### Research Question:
Do counties with higher walkability indexes in the United States have lower prevalence of frequent mental distress among residents?

### Methods
I combined the EPA walkability index (originally block-group level) and CDC public health records. Block-group walkability records are aggregated into county-level average values. I cleaned and matched datasets at the county level using FIPS codes, applied Pearson correlation tests to examine variable relationships, and created exploratory data visualizations.

### Visualization
![Walkability Index vs Mental Distress Scatter Plot](images/scatter_fitting_plot.png)
![Data Density: Walkability vs Mental Distress](images/hexbin_density_plot.png)

### Results
The analysis reveals a statistically significant negative correlation between county walkability index and mental distress prevalence (Pearson r = -0.425, p < 0.001). Counties with higher walkability scores generally report a lower share of residents experiencing frequent mental distress.

### Limitations
Results describe this county-level sample only. The relationship is correlational rather than causal. Confounding factors including income and urban-rural status are not controlled, so conclusions should not be overgeneralized.

### Project Repository
[View Code and README](https://github.com/ZhaiXiaoNan-um/CISC7204-MC648113-2026GitHub/tree/main/data-science-project/U.S. Walkability‑Mental‑Health Correlation)

### Status:
Completed