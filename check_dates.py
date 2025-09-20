import sqlite3
from datetime import datetime, timedelta

# Connect to the database
conn = sqlite3.connect('assistant_demo.db')
cursor = conn.cursor()

# Get the earliest and latest timestamps
cursor.execute("SELECT MIN(timestamp), MAX(timestamp) FROM metrics")
min_time, max_time = cursor.fetchone()
print(f"Earliest timestamp: {min_time}")
print(f"Latest timestamp: {max_time}")

# Current time
now = datetime.now()
print(f"Current time: {now.isoformat()}")

# Time window for 24 hours
start_time = now - timedelta(hours=24)
print(f"24-hour window start: {start_time.isoformat()}")

# Check how many records are in the 24-hour window
cursor.execute("SELECT COUNT(*) FROM metrics WHERE timestamp >= ?", (start_time.isoformat(),))
count = cursor.fetchone()[0]
print(f"Records in last 24 hours: {count}")

# Check total records
cursor.execute("SELECT COUNT(*) FROM metrics")
total_count = cursor.fetchone()[0]
print(f"Total records: {total_count}")

conn.close()