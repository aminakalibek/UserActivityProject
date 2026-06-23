import pandas as pd
import psycopg2
import matplotlib.pyplot as plt
import seaborn as sns

conn = psycopg2.connect(
    dbname="social_network",
    user="postgres",
    password="1234",
    host="localhost"
)

df = pd.read_sql("SELECT * FROM Activities", conn)

print(df.head())

df['action_type'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Activity Distribution")
plt.show()

df['timestamp'] = pd.to_datetime(df['timestamp'])

df['date'] = df['timestamp'].dt.date

dau = df.groupby('date')['user_id'].nunique()

print(dau)
dau.plot(marker='o')
plt.title("DAU - Daily Active Users")
plt.show()

df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
df['day'] = pd.to_datetime(df['timestamp']).dt.day_name()

heatmap = df.pivot_table(
    index='day',
    columns='hour',
    values='user_id',
    aggfunc='count'
)

sns.heatmap(heatmap, cmap="Blues")
plt.title("User Activity Heatmap")
plt.show()

