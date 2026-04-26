# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('data.csv')

print("----- Original Data -----")
print(df.head())
df = df.drop_duplicates()
df = df.dropna()  
df.columns = df.columns.str.lower()

print("\n----- Cleaned Data -----")
print(df.head())

print("\n----- Summary Statistics -----")
print(df.describe())

if 'amount' in df.columns:
    filtered_df = df[df['amount'] > 1000]
    print("\n----- Filtered Data (amount > 1000) -----")
    print(filtered_df.head())
else:
    print("\n(No 'amount' column found, skipping filtering step)")


if 'category' in df.columns:
    grouped = df.groupby('category').mean(numeric_only=True)
    print("\n----- Grouped Data (by category) -----")
    print(grouped)
else:
    print("\n(No 'category' column found, skipping grouping step)")


print("\n----- Insights -----")
print(f"Total Rows: {len(df)}")
print(f"Total Columns: {len(df.columns)}")

if 'amount' in df.columns:
    print(f"Average Amount: {df['amount'].mean()}")
    print(f"Maximum Amount: {df['amount'].max()}")


if 'amount' in df.columns:
    plt.figure()
    df['amount'].hist()
    plt.title("Distribution of Amount")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    plt.show()

if 'category' in df.columns and 'amount' in df.columns:
    plt.figure()
    df.groupby('category')['amount'].mean().plot(kind='bar')
    plt.title("Average Amount by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Amount")
    plt.show()