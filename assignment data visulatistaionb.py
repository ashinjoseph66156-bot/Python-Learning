import seaborn as sns

# Load the 'taxis' dataset
df = sns.load_dataset("taxis")

print(df.head())

print(df.isnull().sum())

# Impute missing values using Mode

cols = ["dropoff_borough","pickup_borough","dropoff_zone","pickup_zone","payment",]

for col in cols:
    df[col]=df[col].fillna(df[col].mode()[0])

    print(df.isnull().sum())
# Drop rows with missing values in critical columns
critical_cols = ["pickup", "dropoff", "distance", "fare", "total"]

before = len(df)
df = df.dropna(subset=critical_cols)
after = len(df)

print(f"Rows removed: {before - after}")
print(df.isnull().sum())

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Convert pickup to datetime and sort by time
df["pickup"] = pd.to_datetime(df["pickup"])
df = df.sort_values("pickup")

# Line chart: fare over time
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x="pickup", y="fare")

plt.title("Taxi Fare Over Time")
plt.xlabel("Pickup Timestamp")
plt.ylabel("Fare")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Group by pickup_borough and sum the fare
borough_fare = df.groupby("pickup_borough")["fare"].sum().reset_index()

# Bar chart
plt.figure(figsize=(8, 6))
sns.barplot(data=borough_fare, x="pickup_borough", y="fare")

plt.title("Total Fare by Pickup Borough")
plt.xlabel("Pickup Borough")
plt.ylabel("Total Fare")
plt.tight_layout()
plt.show()


# Count trips for each payment method
payment_counts = df["payment"].value_counts()

# Pie chart
plt.figure(figsize=(7, 7))
plt.pie(
    payment_counts.values,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribution of Trips by Payment Method")
plt.tight_layout()
plt.show()

#  histogarm

plt.figure(figsize=(10, 6))
sns.histplot(data=df, x="distance", bins=40, kde=True)

plt.title("Distribution of Trip Distance")
plt.xlabel("Distance (miles)")
plt.ylabel("Number of Trips")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# box p[lot

plt.figure(figsize=(9, 6))
sns.boxplot(data=df, x="pickup_borough", y="tip")

plt.title("Distribution of Tip Amount by Pickup Borough")
plt.xlabel("Pickup Borough")
plt.ylabel("Tip Amount")
plt.tight_layout()
plt.show()

#Visualizations using Seaborn:
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="pickup_borough")

plt.title("Number of Trips by Pickup Borough")
plt.xlabel("Pickup Borough")
plt.ylabel("Number of Trips")
plt.tight_layout()
plt.show()

#scaterr plot
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="distance", y="fare", hue="pickup_borough", alpha=0.6)

plt.title("Distance vs Fare by Pickup Borough")
plt.xlabel("Distance (miles)")
plt.ylabel("Fare")
plt.legend(title="Pickup Borough")
plt.tight_layout()
plt.show()

## Correlation matrix of the numerical columns
num_cols = ["distance", "fare", "tip", "tolls", "total"]
corr = df[num_cols].corr()

# Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5, vmin=-1, vmax=1)

plt.title("Correlation Heatmap of Numerical Variables")
plt.tight_layout()
plt.show()

# Keep only the 5 busiest pickup zones so the colors stay readable
top_zones = df["pickup_zone"].value_counts().head(5).index
df_top = df[df["pickup_zone"].isin(top_zones)]

# Pair plot
sns.pairplot(
    df_top,
    vars=["distance", "fare", "tip", "total"],
    hue="pickup_zone",
    diag_kind="kde",
    plot_kws={"alpha": 0.6}
)

plt.suptitle("Pair Plot of Trip Variables by Pickup Zone", y=1.02)
plt.show()
# violin plot
plt.figure(figsize=(8, 6))
sns.violinplot(data=df, x="payment", y="fare")

plt.title("Distribution of Fare by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Fare")
plt.tight_layout()
plt.show()