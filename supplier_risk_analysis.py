import pandas as pd

df = pd.read_csv("Canada_Business_Insolvencies.csv")

# Preview the dataset
print(df.head())

# check the number of rows and columns
print(df.shape)

#inspect column names and data types
df.info()

# check for missing values
print(df.isnull().sum())

# Generate descriptive statistics
print(df.describe())

# convert date from string to datetime
df["Date"] = pd.to_datetime(df["Date"])

df.info()

# check for duplicates
print(df.duplicated(). sum())

print(df["Date"].duplicated().sum())

# sort values chronologically
df = df.sort_values("Date")

# check the date range
print(df["Date"].min())
print(df["Date"].max())

# validate total
print(df["Business_Insolvencies"].sum())

# unique year
print(df["Year"].nunique())

# number of insolvencies in 2024
data_2024 = df[df["Year"] == 2024]

print(data_2024)

print(data_2024["Business_Insolvencies"].sum())

# how many insolvencies occurred in each year?
annual_totals = df.groupby("Year")["Business_Insolvencies"].sum()
print(annual_totals)

#combine / compare January-October across all six years
ytd_data = df[df["Month"] <= 10]
ytd_totals = ytd_data.groupby("Year")["Business_Insolvencies"].sum()
print(ytd_totals)

# all insolvency data for 2025
data_2025 = df[df["Year"] == 2025]
print(data_2025)

# calculate the total solvencies for 2023
data_2023 =df[df["Year"] == 2023]
print(data_2023["Business_Insolvencies"].sum())

# Calculate the average monthly insolvencies for each complete year from 2021 to 2025
ybw_data = df[df["Year"].between(2021, 2025)]
annual_average = ybw_data.groupby("Year")["Business_Insolvencies"].mean()
print(annual_average.round(1))

# Display the five months with the highest insolvencies, including their dates.
data_highest_5_months = df.sort_values("Business_Insolvencies", ascending=False).head(5)
print(data_highest_5_months[["Date", "Business_Insolvencies"]])

# Calculate January–October total insolvencies for each year and sort from highest to lowest
data_Jan_Oct = df[df["Month"].between(1,10)]
ytd_totals = data_Jan_Oct.groupby("Year")["Business_Insolvencies"].sum()
print(ytd_totals.sort_values(ascending=False))

# Calculate the total number of business insolvencies for each year between 2022 and 2024, sorted from highest to lowest.
data_2022_2024 = df[df["Year"].between(2022, 2024)]
annual_totals = data_2022_2024.groupby("Year")["Business_Insolvencies"].sum()
print(annual_totals.sort_values(ascending=False))

# compare January to October across all years
ytd_data = df[df["Month"] <= 10]
ytd_totals = ytd_data.groupby("Year")["Business_Insolvencies"].sum()
ytd_totals = ytd_totals.sort_index()
print(ytd_totals)

# calculate year-on-year percentage change
yoy_change = (ytd_totals.pct_change() * 100).round(1)
print(yoy_change)

ytd_summary = pd.DataFrame({
    "Total_Insolvencies": ytd_totals,
    "YoY_Change": yoy_change
})

print(ytd_summary)

# calculate month-on-month and rolling 12-month trends
df = df.sort_values("Date")

# Month-on-month percentage change

df["MoM_Change"] = (
    df["Business_Insolvencies"].pct_change()*100
).round(1)

# Rolling 12-month total
df["Rolling_12_Months"] = (
    df["Business_Insolvencies"].rolling(window=12).sum()
)

print(df.tail(12))

# create visualization
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))

plt.bar(
    ytd_totals.index.astype(str),
    ytd_totals.values,
    color="#17365D"
)

plt.title("Canadian Business Insolvencies: January-October")
plt.xlabel("Year")
plt.ylabel("Number of Business Insolvencies")
plt.tight_layout()

plt.savefig("Canada_Insolvencies_YTD.png", dpi=300)

plt.show()

# Export analysis
df.to_csv("Canada_Insolvencies_Analyzed.csv", index=False)

ytd_summary.to_csv("Canada_Insolvencies_YTD_Summary.csv")