import sqlite3

# 1. CONNECT
conn = sqlite3.connect('weather_data.db')
cursor = conn.cursor()

# 2. LOAD (The "L" in ELT)
# Create a table that accepts "dirty" data (strings)
cursor.execute("CREATE TABLE IF NOT EXISTS raw_weather (city TEXT, temp TEXT)")

# Insert messy data (extra spaces, weird casing)
messy_data = [('  NEW YORK  ', '72F'), ('london', '15C'), (' TOKYO ', '25C')]
cursor.executemany("INSERT INTO raw_weather VALUES (?, ?)", messy_data)
conn.commit()

# 3. TRANSFORM (The "T" in ELT - Done with SQL!)
# This is what the instructor is looking for in Category C/D
cursor.execute("""
    UPDATE raw_weather 
    SET city = UPPER(TRIM(city)),
        temp = REPLACE(temp, 'F', '') -- Example cleaning
""")

# 4. VERIFY
cursor.execute("SELECT * FROM raw_weather")
print("Cleaned Data:", cursor.fetchall())

conn.commit()
conn.close()