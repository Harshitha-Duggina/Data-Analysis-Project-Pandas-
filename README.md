#### DATA ANALYSIS PROJECT USING PANDAS
## Overview
This project demonstrates basic data analysis using Python and Pandas.The dataset is loaded from a CSV file,cleaned,and analysed to generate summary statistics,filterated
results,and grouped insights.

## Objectives
* Load data from CSV file
* Perform data cleaning
* Apply filtering and grouping operations
* Generate summary statistics
* Visualize data using graphs

## Dataset Description
The dataset contains simple transaction data with the following columns:
* id-Unique identifier
* name-Name of the person
* category-Product category(Electronics,Clothing,Groceries)
* amount-Transaction amount
* date-Transacrion date

## Technologies Used
* Python
* Pandas
* Matplotlib

## Steps performed
# 1. Data Loading
Loaded CSV file using Pandas:
df = pd.read_csv('data.csv')
# 2. Data Cleaning
Removed duplicate rows
Removed missing values
Standardized column names to lowercase
# 3. Summary Statistics
Used df.describe() to understand data distribution
# 4. Filtering
Filtered transactions where amount > 1000
# 5. Grouping
Grouped data by category and calculated mean values
# 6. Insights Generation
Total number of rows and columns
Average and maximum transaction amount
# 7. Visualization (Optional)
Histogram of amount distribution
Bar chart of average amount by category

## Key Insights
Electronics category has higher transaction values
High-value transactions (>1000) are fewer but significant
Average amount varies across categories

## Deliverables
Python Script (Data Analysis.py)
Dataset (data.csv)
Graphs (optional)

## How to Run the Project
Install required libraries:
       pip install pandas matplotlib
Place data.csv in the same folder as the script
Run the program:
       python Data Analysis.py

## Future Improvements
* Add more complex datasets
* Perform advanced analysis(trend analysis,segmentation)
* Create interactive dashboards

## Author
Harshitha Duggina

