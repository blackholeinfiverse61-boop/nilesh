import sqlite3

# Connect to the database
conn = sqlite3.connect('assistant_demo.db')
cursor = conn.cursor()

# Check if metrics table exists and has data
try:
    cursor.execute("SELECT COUNT(*) FROM metrics")
    count = cursor.fetchone()[0]
    print(f"Metrics table has {count} records")
    
    if count > 0:
        # Get some sample data
        cursor.execute("SELECT * FROM metrics LIMIT 5")
        rows = cursor.fetchall()
        print("Sample records:")
        for row in rows:
            print(row)
    else:
        print("Metrics table is empty")
        
    # Check other tables
    tables = ['summaries', 'tasks', 'responses', 'embeddings', 'coach_feedback']
    for table in tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"{table} table has {count} records")
        except Exception as e:
            print(f"Error checking {table} table: {e}")
            
except Exception as e:
    print(f"Error checking metrics table: {e}")

conn.close()