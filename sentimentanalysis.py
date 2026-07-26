from wordcloud import WordCloud
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt
print("Program Started")

df = pd.read_csv(
    "twitter_reviews.csv",
    encoding="latin-1",
    header=None,
    nrows=5
)
df.columns = [
    "Sentiment",
    "ID",
    "Date",
    "Query",
    "User",
    "Review"
]
print("CSV Loaded Successfully")
print(df.head())
print(df.info())
print(df.columns)
print(df.shape)
print(df["Review"].head(10))
print(df["Sentiment"].value_counts())
df["Sentiment"] = df["Sentiment"].replace({
    0: "Negative",
    4: "Positive"
})

print(df.head())
print(df["Sentiment"].value_counts())
sentiment_counts = df["Sentiment"].value_counts()

sentiment_counts.plot(kind="bar")

plt.title("Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.show()
sentiment_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Sentiment Distribution")
plt.ylabel("")
plt.show()
df.to_csv("sentiment_output.csv", index=False)

print("Processed dataset saved successfully!")
positive = (df["Sentiment"] == "Positive").sum()
negative = (df["Sentiment"] == "Negative").sum()

print("\nBusiness Insights")
print("--------------------")
print("Positive Reviews :", positive)
print("Negative Reviews :", negative)

if positive > negative:
    print("Overall customer satisfaction is high.")
else:
    print("Customer satisfaction needs improvement.")
    text = " ".join(df["Review"].astype(str))

wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white"
).generate(text)

plt.figure(figsize=(12,6))
plt.imshow(wordcloud)
plt.axis("off")
plt.title("Most Frequent Words")
plt.show()


words = " ".join(df["Review"].astype(str)).lower().split()

common = Counter(words).most_common(20)

print(common)
positive = df[df["Sentiment"]=="Positive"]

print(positive.head())
negative = df[df["Sentiment"]=="Negative"]

print(negative.head())
positive.to_csv("positive_reviews.csv",index=False)

negative.to_csv("negative_reviews.csv",index=False)
