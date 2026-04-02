import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print("First 5 Rows:\n", df.head())

# Dataset info
print("\nDataset Info:\n")
print(df.info())

# Graph 1: Movies vs TV Shows
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.show()

# Graph 2: Top 10 countries
top_countries = df['country'].value_counts().head(10)

top_countries.plot(kind='bar')
plt.title("Top 10 Countries Producing Content")
plt.xticks(rotation=45)
plt.show()