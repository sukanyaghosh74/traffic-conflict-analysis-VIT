import pandas as pd
import matplotlib.pyplot as plt
import random
from datetime import datetime, timedelta

# -----------------------------
# 1. Generate time intervals
# -----------------------------
start_time = datetime.strptime("17:00", "%H:%M")
intervals = 36  # 3 hours, 5-min intervals

time_slots = []
for i in range(intervals):
    current_time = start_time + timedelta(minutes=5*i)
    time_slots.append(current_time.strftime("%H:%M"))

# -----------------------------
# 2. Generate realistic data
# -----------------------------
data = []

for t in time_slots:
    hour = int(t.split(":")[0])

    # Peak hour multiplier
    if 17 <= hour <= 18:
        multiplier = 1.5
    else:
        multiplier = 1.0

    entry = {
        "Time": t,
        "U_Turn": int(random.randint(2,10) * multiplier),
        "Signal_Jump": int(random.randint(5,20) * multiplier),
        "Wrong_Way": int(random.randint(1,8) * multiplier),
        "Near_Miss": int(random.randint(3,15) * multiplier)
    }
    data.append(entry)

df = pd.DataFrame(data)

# -----------------------------
# 3. Save raw + cleaned data
# -----------------------------
df.to_excel("data/raw_data.xlsx", index=False)
df.to_excel("data/cleaned_data.xlsx", index=False)

# -----------------------------
# 4. Summary stats
# -----------------------------
summary = df.drop(columns=["Time"]).sum()
summary_df = summary.reset_index()
summary_df.columns = ["Violation_Type", "Count"]
summary_df.to_excel("analysis/analysis_summary.xlsx", index=False)

# -----------------------------
# 5. Risk Score Calculation
# -----------------------------
# Assign weights (based on severity)
weights = {
    "U_Turn": 2,
    "Signal_Jump": 3,
    "Wrong_Way": 5,
    "Near_Miss": 4
}

df["Risk_Score"] = (
    df["U_Turn"] * weights["U_Turn"] +
    df["Signal_Jump"] * weights["Signal_Jump"] +
    df["Wrong_Way"] * weights["Wrong_Way"] +
    df["Near_Miss"] * weights["Near_Miss"]
)

# Save updated dataset
df.to_excel("analysis/analysis_with_risk.xlsx", index=False)

# -----------------------------
# 6. Most Dangerous Time Window
# -----------------------------
max_risk_row = df.loc[df["Risk_Score"].idxmax()]
danger_time = max_risk_row["Time"]
danger_score = max_risk_row["Risk_Score"]

# Save result
with open("analysis/most_dangerous_time.txt", "w") as f:
    f.write(f"Most Dangerous Time: {danger_time}\n")
    f.write(f"Risk Score: {danger_score}\n")

# -----------------------------
# 7. Correlation Analysis
# -----------------------------
correlation = df.drop(columns=["Time"]).corr()
correlation.to_excel("analysis/correlation_matrix.xlsx")

# Plot correlation heatmap (simple)
plt.figure()
plt.imshow(correlation)
plt.colorbar()
plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("analysis/charts/correlation_heatmap.png")
plt.close()

# -----------------------------
# 8. Charts
# -----------------------------

# Pie chart
plt.figure()
plt.pie(summary, labels=summary.index, autopct='%1.1f%%')
plt.title("Violation Distribution")
plt.tight_layout()
plt.savefig("analysis/charts/violations_pie.png")
plt.close()

# Line chart (violations over time)
plt.figure()
df.set_index("Time")[["U_Turn","Signal_Jump","Wrong_Way","Near_Miss"]].plot()
plt.title("Traffic Violations Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("analysis/charts/hourly_trend.png")
plt.close()

# Bar chart
plt.figure()
summary.plot(kind='bar')
plt.title("Violation Comparison")
plt.tight_layout()
plt.savefig("analysis/charts/conflict_distribution.png")
plt.close()

# Risk score trend
plt.figure()
df.plot(x="Time", y="Risk_Score")
plt.title("Risk Score Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("analysis/charts/risk_trend.png")
plt.close()

# -----------------------------
# 9. Console Output
# -----------------------------
print("Analysis complete.")
print(f"Most Dangerous Time: {danger_time} (Risk Score: {danger_score})")