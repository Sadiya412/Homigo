import pandas as pd

# 1. Load the raw dataset
raw_path = "data/raw/accommodations_raw.csv"
df = pd.read_csv(raw_path)

print("Original shape:", df.shape)
print("\nMissing values per column:")
print(df.isnull().sum())

# 2. Basic cleaning
# Strip extra spaces from text columns
text_cols = [
    "property_name", "campus_name", "locality", "accommodation_type",
    "room_type", "food_available", "wifi_available", "laundry_available",
    "attached_bathroom", "electricity_included", "furnishing",
    "source", "verification_status", "availability_status"
]
for col in text_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip()

# Make sure numeric columns are numbers (blanks stay NaN honestly)
df["distance_km"] = pd.to_numeric(df["distance_km"], errors="coerce")
df["sharing_capacity"] = pd.to_numeric(df["sharing_capacity"], errors="coerce")
df["monthly_rent"] = pd.to_numeric(df["monthly_rent"], errors="coerce")
df["deposit"] = pd.to_numeric(df["deposit"], errors="coerce")

# Remove exact duplicate rows if any
df = df.drop_duplicates()

# 3. Save the cleaned dataset
clean_path = "data/processed/accommodations_clean.csv"
df.to_csv(clean_path, index=False)
print("\nCleaned dataset saved to:", clean_path)

# 4. Quick Exploratory Data Analysis (EDA)
print("\n--- Count by Campus ---")
print(df["campus_name"].value_counts())

print("\n--- Count by Accommodation Type ---")
print(df["accommodation_type"].value_counts())

print("\n--- Average Monthly Rent by Campus (INR) ---")
print(df.groupby("campus_name")["monthly_rent"].mean().round(0))

print("\n--- Average Monthly Rent by Room Type (INR) ---")
print(df.groupby("room_type")["monthly_rent"].mean().round(0))

print("\n--- Min & Max Rent Overall (INR) ---")
print("Min:", df["monthly_rent"].min(), "| Max:", df["monthly_rent"].max())
