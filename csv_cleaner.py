import pandas as pd

path = input("Enter CSV file path: ")

data = pd.read_csv(path)
data = data.drop_duplicates()
data = data.dropna(how="all")

for column in data.select_dtypes(include=["object"]):
    data[column] = data[column].str.strip()

data.to_csv("cleaned_data.csv", index=False)

print("CSV cleaned successfully!")
