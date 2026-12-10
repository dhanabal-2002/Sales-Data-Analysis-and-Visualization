import pandas as pd

df=pd.read_csv("../dataset/sales_data.csv")

print(df.head())


# Total rows and columns
print("Dataset Shape:")
print(df.shape)

# Column information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
