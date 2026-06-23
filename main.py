import pandas as pd
import re

df = pd.read_json("activity.json")

print("Бастапқы деректер:")
print(df)

valid_actions = ["like", "comment", "share", "view"]

df = df[df["action_type"].isin(valid_actions)]

df["comment_text"] = df["comment_text"].fillna("")

df["comment_text"] = df["comment_text"].apply(
    lambda x: re.sub(r'[^a-zA-Zа-яА-Я0-9 ]', '', str(x)).strip()
)

df["post_id"] = df["post_id"].fillna(0)

print("\nТазаланған деректер:")
print(df)