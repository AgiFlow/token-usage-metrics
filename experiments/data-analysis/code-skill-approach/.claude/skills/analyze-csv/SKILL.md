---
name: analyze-csv
description: Analyze CSV data, compute statistics, and prepare data for visualization
---

# CSV Analysis Skill

You are helping analyze CSV data and prepare it for visualization. Follow these steps:

## 1. Read and Parse CSV Data

Write a script (Python recommended) to:
- Read the CSV file
- Parse the data into a structured format (pandas DataFrame)
- Handle headers correctly
- Validate data types

## 2. Compute Required Statistics

Calculate the following metrics:

### Average by Department
- Group data by department
- Calculate mean salary for each department
- Calculate mean performance_score for each department

### Top Performers
- Sort employees by performance_score (descending)
- Select the top 3 performers
- Return name and score for each

### Correlation Analysis
- Calculate Pearson correlation coefficient between:
  - years_experience (independent variable)
  - salary (dependent variable)

### Distribution Analysis
- Count employees by location
- Calculate percentages for pie chart

## 3. Prepare Data for Visualization

Structure the data for easy plotting:
- Department-level aggregates (for bar charts)
- Individual records (for scatter plots)
- Distribution counts (for pie charts)

## 4. Save Results

Export analysis results as JSON:
```json
{
  "average_salary_by_dept": {...},
  "average_performance_by_dept": {...},
  "top_performers": [...],
  "experience_salary_correlation": 0.xx,
  "location_distribution": {...}
}
```

## Environment Setup

**IMPORTANT: Always use a Python virtual environment for this task.**

Before running any Python scripts, set up a virtual environment:

```bash
# Create virtual environment (if not already created)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Install required packages
pip install pandas matplotlib numpy
```

## Script Template (Python with pandas)

```python
import pandas as pd
import json
import os

# Read CSV
df = pd.read_csv('../shared/sample-data.csv')

# Calculate averages by department
avg_salary = df.groupby('department')['salary'].mean().round(2).to_dict()
avg_performance = df.groupby('department')['performance_score'].mean().round(2).to_dict()

# Top 3 performers
top_performers = df.nlargest(3, 'performance_score')[['name', 'performance_score']].to_dict('records')
top_performers = [{'name': p['name'], 'score': p['performance_score']} for p in top_performers]

# Correlation
correlation = round(df['years_experience'].corr(df['salary']), 3)

# Location distribution
location_dist = df['location'].value_counts().to_dict()

# Prepare results
results = {
    'average_salary_by_dept': avg_salary,
    'average_performance_by_dept': avg_performance,
    'top_performers': top_performers,
    'experience_salary_correlation': correlation,
    'location_distribution': location_dist
}

# Create output directory
os.makedirs('output', exist_ok=True)

# Save results
with open('output/analysis_summary.json', 'w') as f:
    json.dump(results, f, indent=2)

print("Analysis complete!")
print(json.dumps(results, indent=2))
```

## Best Practices
- Handle edge cases (empty data, missing values)
- Round floating-point numbers appropriately
- Validate data types before calculations
- Create output directory if it doesn't exist
- Log progress for debugging
