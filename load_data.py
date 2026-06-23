import json
import psycopg2

conn = psycopg2.connect(
    dbname="social_network",
    user="postgres",
    password="1234",
    host="localhost"
)

cur = conn.cursor()

with open("activity.json", "r") as file:
    data = json.load(file)

    for item in data:
        cur.execute("""
            INSERT INTO Activities 
            (activity_id, user_id, action_type, post_id, comment_text, timestamp)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            item["event_id"],
            item["user_id"],
            item["action_type"],
            item["post_id"] if item["post_id"] is not None else None,
            item["comment_text"],
            item["timestamp"]
        ))

conn.commit()
cur.close()
conn.close()

print("DATA LOADED")