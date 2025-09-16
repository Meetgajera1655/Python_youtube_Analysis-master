import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r'E:\Data Analyst\video_id_info.csv',on_bad_lines='skip',low_memory=False)

## lets find out missing values in your data
df.isnull().sum()

## drop missing values as we have very few & lets update dataframe as well..
df.dropna(inplace=True)
df.isnull().sum()


##1. How many total comments are there in the dataset?

print(df["comment_text"].count())

##2. Which video_id has the most comments?

most_commented_video = df['video_id'].value_counts().idxmax()
print(most_commented_video)

# 3. Average likes per comment

df["likes"] = pd.to_numeric(df["likes"], errors="coerce")
avg_likes_per_comment = df["likes"].mean()
print("Average likes per comment:", avg_likes_per_comment)

#4. How many comments received zero likes?

print((df["likes"] == 0).sum())

#5. Which comment has the highest number of likes?

df["likes"] = pd.to_numeric(df["likes"], errors="coerce")
max_like_row = df.loc[df["likes"].idxmax()]

print("Most liked comment:", max_like_row["comment_text"])
print("Number of likes:", max_like_row["likes"])

#6. Which video_id has the most liked comment?

df["likes"] = pd.to_numeric(df["likes"], errors="coerce")
max_like_row = df.loc[df["likes"].idxmax()]

print("Video ID with most liked comment:", max_like_row["video_id"])
print("Number of likes:", max_like_row["likes"])

#7. What is the average number of replies per comment?

df["replies"] = pd.to_numeric(df["replies"], errors="coerce")
avg_replies_per_comment = df["replies"].mean()

print("Average replies per comment:", avg_replies_per_comment)

#8. How many comments have more than 10 replies?

print(df[df["replies"] > 10][["comment_text", "replies"]])

#9. Which video has the highest total likes across all its comments?

video_likes = df.groupby('video_id')['likes'].sum()
video_with_most_likes = video_likes.idxmax()
max_total_likes = video_likes.max()

print("Video with highest total likes:", video_with_most_likes)
print("Total likes:", max_total_likes)

#10. Are there comments that received both zero likes and zero replies? If yes, how many?

zero_like_reply_count = ((df['likes'] == 0) & (df['replies'] == 0)).sum()

print("Number of comments with zero likes and zero replies:", zero_like_reply_count)

































