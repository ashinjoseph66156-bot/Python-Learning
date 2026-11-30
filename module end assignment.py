
# Social Media Engagement Analytics Using Python

# import libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import re


# Task 1 - Data Import and Setup

# read csv file

df = pd.read_csv(r"C:\Users\ny040w\Downloads\social_media_engagement_5000.csv")

# display first five rows

print(df.head())

# display last five rows

print(df.tail())

# check shape

print(df.shape)

# check columns

print(df.columns)

# check information

df.info()

# check data types

print(df.dtypes)

# convert date column into datetime

df['posted_at'] = pd.to_datetime(
    df['posted_at'],
    format='%d-%m-%Y',
    errors='coerce'
)

# numpy array operations

likes = df['likes'].to_numpy()

print("Likes array:")
print(likes)

print("Total likes:", np.nansum(likes))
print("Average likes:", np.nanmean(likes))
print("Maximum likes:", np.nanmax(likes))
print("Minimum likes:", np.nanmin(likes))


# Task 2 - Data Cleaning

# check missing values

print("Missing values:")
print(df.isnull().sum())

# check missing values using isna

print(df.isna().sum())

# check duplicate values

print("Duplicate values:")
print(df.duplicated().sum())

# remove duplicate rows

df = df.drop_duplicates()

# convert numerical columns

numeric_columns = [
    'age',
    'likes',
    'comments',
    'shares',
    'watch_time_sec',
    'impression_count',
    'follower_count',
    'engagement_rate'
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors='coerce')

# correct unrealistic age values

df.loc[
    (df['age'] < 13) | (df['age'] > 100),
    'age'
] = np.nan

# correct negative values

count_columns = [
    'likes',
    'comments',
    'shares',
    'watch_time_sec',
    'impression_count',
    'follower_count'
]

for column in count_columns:
    df.loc[df[column] < 0, column] = np.nan

# correct engagement rate

df.loc[
    (df['engagement_rate'] < 0) |
    (df['engagement_rate'] > 1),
    'engagement_rate'
] = np.nan

# fill missing numerical values using median

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# categorical columns

category_columns = [
    'gender',
    'country',
    'post_type',
    'post_category',
    'device_type',
    'sentiment'
]

# standardize categories

for column in category_columns:
    df[column] = (
        df[column]
        .astype('string')
        .str.strip()
        .str.lower()
    )

# correct gender labels

df['gender'] = df['gender'].replace({
    'm': 'male',
    'f': 'female',
    'non binary': 'non-binary'
})

# fill missing values using forward fill

df[category_columns] = df[category_columns].ffill()

# fill missing values using backward fill

df[category_columns] = df[category_columns].bfill()

# fill remaining missing categorical values using mode

for column in category_columns:
    mode_value = df[column].mode()

    if not mode_value.empty:
        df[column] = df[column].fillna(mode_value[0])

# remove rows with missing important values

df = df.dropna(subset=['posted_at', 'user_id', 'post_id'])

# clean sentiment labels

df['sentiment'] = df['sentiment'].replace({
    'pos': 'positive',
    'neg': 'negative',
    'neu': 'neutral'
})

# clean hashtags

df['hashtags'] = (
    df['hashtags']
    .fillna('')
    .astype(str)
    .str.lower()
    .str.strip()
)

# extract hashtag count

df['hashtag_count'] = df['hashtags'].apply(
    lambda x: len(re.findall(r'#\w+', x))
)

# check missing values after cleaning

print("Missing values after cleaning:")
print(df.isnull().sum())

print("Cleaned data:")
print(df.head())


# Task 3 - Data Exploration Using Pandas

# display dataset

print(df.head())
print(df.tail())

# check shape and columns

print(df.shape)
print(df.columns)

# check information and data types

df.info()

print(df.dtypes)

# summary statistics

print(df.describe())

# categorical distribution

print("Gender distribution:")
print(df['gender'].value_counts())

print("Post type distribution:")
print(df['post_type'].value_counts())

print("Post category distribution:")
print(df['post_category'].value_counts())

print("Country distribution:")
print(df['country'].value_counts())

print("Sentiment distribution:")
print(df['sentiment'].value_counts())

print("Device distribution:")
print(df['device_type'].value_counts())

# unique values

print("Unique gender:")
print(df['gender'].unique())

print("Unique post type:")
print(df['post_type'].unique())

# number of unique values

print("Unique countries:")
print(df['country'].nunique())

print("Unique categories:")
print(df['post_category'].nunique())

# correlation matrix

correlation = df.select_dtypes(include='number').corr()

print("Correlation matrix:")
print(correlation)

# average likes by post type

print("Average likes by post type:")

print(df.groupby('post_type')['likes'].mean())

# impressions by country

print("Average impressions by country:")

print(df.groupby('country')['impression_count'].mean())


# Task 4 - Data Wrangling

# create engagement score

df['engagement_score'] = (
    df['likes'] + df['comments'] + df['shares']
)

print("Engagement score:")

print(df[['likes', 'comments', 'shares', 'engagement_score']].head())

# create log transformed columns

df['log_likes'] = np.log1p(df['likes'])

df['log_comments'] = np.log1p(df['comments'])

df['log_shares'] = np.log1p(df['shares'])

# group by post type

print("Post type summary:")

print(df.groupby('post_type')[
    ['likes', 'comments', 'shares', 'engagement_rate']
].mean())

# group by country

print("Country summary:")

print(df.groupby('country')[
    ['impression_count', 'watch_time_sec', 'engagement_rate']
].mean())

# group by sentiment

print("Sentiment summary:")

print(df.groupby('sentiment')[
    ['likes', 'comments', 'shares', 'engagement_rate']
].mean())

# sort posts by engagement score

sorted_data = df.sort_values(
    by='engagement_score',
    ascending=False
)

print("Top 10 posts:")

print(sorted_data.head(10))


# Task 5 - Statistical Analysis

# calculate statistical values

columns = [
    'likes',
    'comments',
    'shares',
    'watch_time_sec',
    'engagement_rate',
    'follower_count'
]

for column in columns:

    print("\nStatistics for:", column)

    print("Mean:", df[column].mean())

    print("Median:", df[column].median())

    print("Mode:", df[column].mode().tolist())

    print("Standard deviation:", df[column].std())

    print("Variance:", df[column].var())

    print("25th percentile:", df[column].quantile(0.25))

    print("50th percentile:", df[column].quantile(0.50))

    print("75th percentile:", df[column].quantile(0.75))

    print("Skewness:", df[column].skew())

    print("Kurtosis:", df[column].kurtosis())


# Task 6 - Data Visualization

# Matplotlib

# 1. scatter plot - likes vs impressions

plt.figure(figsize=(7, 5))

plt.scatter(df['likes'], df['impression_count'])

plt.title("Likes vs Impressions")

plt.xlabel("Likes")

plt.ylabel("Impressions")

plt.show()


# 2. line chart - daily engagement trend

daily = df.groupby(
    df['posted_at'].dt.date
)['engagement_rate'].mean()

plt.figure(figsize=(10, 5))

plt.plot(daily.index, daily.values)

plt.title("Daily Engagement Trend")

plt.xlabel("Date")

plt.ylabel("Engagement Rate")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# 3. bar chart - posts by category

plt.figure(figsize=(7, 5))

df['post_category'].value_counts().plot(kind='bar')

plt.title("Posts by Category")

plt.xlabel("Category")

plt.ylabel("Number of Posts")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# 4. pie chart - gender distribution

plt.figure(figsize=(6, 6))

df['gender'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Gender Distribution")

plt.ylabel("")

plt.show()


# 5. histogram - age distribution

plt.figure(figsize=(7, 5))

plt.hist(df['age'], bins=15, edgecolor='black')

plt.title("Age Distribution")

plt.xlabel("Age")

plt.ylabel("Frequency")

plt.show()


# 6. box plot - engagement rate

plt.figure(figsize=(7, 5))

plt.boxplot(df['engagement_rate'])

plt.title("Engagement Rate")

plt.ylabel("Engagement Rate")

plt.show()


# Seaborn

# 7. count plot - post type

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x='post_type')

plt.title("Post Type Distribution")

plt.show()


# 8. bar plot - average likes by category

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x='post_category',
    y='likes'
)

plt.title("Average Likes by Category")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# 9. violin plot - followers vs sentiment

plt.figure(figsize=(7, 5))

sns.violinplot(
    data=df,
    x='sentiment',
    y='follower_count'
)

plt.title("Followers vs Sentiment")

plt.show()


# 10. pair plot - numeric features

sns.pairplot(
    df[['likes', 'comments', 'shares',
        'engagement_rate', 'follower_count']].sample(
        min(300, len(df)),
        random_state=1
    )
)

plt.show()


# 11. heatmap - correlation matrix

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Matrix")

plt.show()


# 12. swarm plot - engagement vs device

sample_data = df.sample(
    min(300, len(df)),
    random_state=1
)

plt.figure(figsize=(7, 5))

sns.swarmplot(
    data=sample_data,
    x='device_type',
    y='engagement_rate'
)

plt.title("Engagement vs Device")

plt.show()


# Plotly interactive charts

# 13. interactive line chart

fig = px.line(
    daily.reset_index(),
    x='posted_at',
    y='engagement_rate',
    title="Daily Engagement Trend"
)

fig.show()


# 14. interactive bar chart

post_likes = df.groupby(
    'post_type'
)['likes'].mean().reset_index()

fig = px.bar(
    post_likes,
    x='post_type',
    y='likes',
    title="Average Likes by Post Type"
)

fig.show()


# 15. interactive scatter chart

fig = px.scatter(
    df,
    x='likes',
    y='impression_count',
    color='sentiment',
    title="Likes vs Impressions"
)

fig.show()


# Final Insights

# content performance

print("\nContent Performance")

post_performance = df.groupby(
    'post_type'
)['engagement_rate'].mean().sort_values(ascending=False)

print("Engagement by post type:")

print(post_performance)

category_performance = df.groupby(
    'post_category'
)['engagement_rate'].mean().sort_values(ascending=False)

print("Engagement by category:")

print(category_performance)

country_performance = df.groupby(
    'country'
)['engagement_rate'].mean().sort_values(ascending=False)

print("Engagement by country:")

print(country_performance)


# user trends

print("\nUser Trends")

print("Age and engagement correlation:")

print(df['age'].corr(df['engagement_rate']))

df['age_group'] = pd.cut(
    df['age'],
    bins=[12, 20, 30, 40, 50, 60, 100]
)

print("Engagement by age group:")

print(df.groupby('age_group', observed=False)['engagement_rate'].mean())

print("Verified account performance:")

print(df.groupby('is_verified')['engagement_rate'].mean())


# behavioral insights

print("\nBehavioral Insights")

print("Average watch time by device:")

print(df.groupby('device_type')['watch_time_sec'].mean())

print("Posting date information:")

print(df['posted_at'].dt.date.value_counts().head())

print("Exact posting hours are not available in this dataset.")


# sentiment analysis

print("\nSentiment Analysis")

sentiment_performance = df.groupby(
    'sentiment'
)['engagement_rate'].mean().sort_values(ascending=False)

print("Engagement by sentiment:")

print(sentiment_performance)

print("Negative and neutral post performance:")

print(
    df[df['sentiment'].isin(['negative', 'neutral'])]
    .groupby('sentiment')[['likes', 'comments', 'shares']]
    .mean()
)


# Project Summary

print("\nPROJECT SUMMARY")

print("Total posts:", len(df))

print("Total likes:", df['likes'].sum())

print("Total comments:", df['comments'].sum())

print("Total shares:", df['shares'].sum())

print("Total impressions:", df['impression_count'].sum())

print("Average engagement rate:", df['engagement_rate'].mean())

print("\nFindings from the dataset:")

print("Best post type:", post_performance.idxmax())

print("Best category:", category_performance.idxmax())

print("Country with highest average engagement:", country_performance.idxmax())

print("Age and engagement correlation:")

print(df['age'].corr(df['engagement_rate']))

print("Verified account performance:")

print(df.groupby('is_verified')['engagement_rate'].mean())

print("Device type and watch time:")

print(df.groupby('device_type')['watch_time_sec'].mean())

print("Best performing sentiment:", sentiment_performance.idxmax())

print("""
Conclusion:

Through this project, I learned how to use Python
for data analysis. I practiced data cleaning, Pandas,
NumPy, statistical analysis and data visualization.

This project helped me understand social media
engagement and user behaviour.

Note:
The dataset contains posting dates but does not contain
exact posting times. Therefore, the best time of day
for impressions cannot be identified.
""")

# save cleaned data

df.to_csv("cleaned_social_media_engagement.csv", index=False)

print("Cleaned data saved successfully.")

print("Assignment completed")
