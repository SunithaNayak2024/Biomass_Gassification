
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="gasification_db"
)

cursor = conn.cursor()

# Load CSV data
df = pd.read_csv("gasification_data.csv")

# Insert data into SQL table
for _, row in df.iterrows():
    query = """
    INSERT INTO reactor_data
    (temperature_C, pressure_bar, biomass_feed_rate_kg_hr,
    hydrogen_percent, carbon_monoxide_percent, efficiency_percent)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        int(row["temperature_C"]),
        float(row["pressure_bar"]),
        float(row["biomass_feed_rate_kg_hr"]),
        float(row["hydrogen_percent"]),
        float(row["carbon_monoxide_percent"]),
        float(row["efficiency_percent"])
    )

    cursor.execute(query, values)

conn.commit()

# SQL query analysis
query = "SELECT temperature_C, efficiency_percent FROM reactor_data"
data = pd.read_sql(query, conn)

# Plot
plt.figure(figsize=(8,5))
plt.plot(data["temperature_C"], data["efficiency_percent"], marker='o')
plt.xlabel("Temperature (°C)")
plt.ylabel("Efficiency (%)")
plt.title("Temperature vs Gasification Efficiency")
plt.grid(True)
plt.savefig("efficiency_plot.png")
plt.show()

print("Project executed successfully!")
