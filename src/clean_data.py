import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/superstore.csv")

# Display original dataset information
print("Original Shape:", df.shape)

# Remove duplicated rows
df = df.drop_duplicates()
# Reset index
df.reset_index(drop=True)

# Save cleaned dataset
df.to_csv("data/cleaned_superstore.csv", index=False)

# Display final dataset information
print("\nCleaning Completed!")
print("Cleaned Shape:", df.shape)
print("Duplicated Rows:", df.duplicated().sum())
print("Missing Values:", df.isnull().sum().sum())