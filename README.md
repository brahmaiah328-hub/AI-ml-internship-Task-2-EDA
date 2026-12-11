# Task 2: Exploratory Data Analysis (Titanic)

## What I did
- Loaded the Titanic dataset with Pandas and checked shape, data types and missing values
- Generated summary statistics: mean, median, std, quartiles and skewness
- Plotted histograms and boxplots for numeric features
- Built a correlation matrix and a pairplot
- Compared survival rate by Sex
- Made an interactive Plotly scatter plot (Age vs Fare)

## Tools
Pandas, Matplotlib, Seaborn, Plotly

## Files
- `EDA_Task2.ipynb`: code
- `Titanic-Dataset.csv`: dataset
- `EDA_Titanic_Plots.pdf`: output plots and screenshots

## Key findings
- Dataset has 891 rows and 12 columns; Age has 177 missing values, Cabin 687 and Embarked 2
- About 38% of passengers survived
- Fare is strongly right-skewed (skew 4.79) with many high outliers; SibSp and Parch are also right-skewed
- Most passengers travelled alone (median SibSp and Parch are 0)
- Pclass and Fare are negatively correlated (-0.55); SibSp and Parch are moderately correlated (0.41)
- Females survived far more than males (about 74% vs 19%)
- Higher fares and higher classes are linked to better survival
