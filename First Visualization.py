# Import libraries
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
tips = sns.load_dataset("tips")

# Preview data (optional)
print(tips.head())


# -----------------------------
# TASK 1: Matplotlib Bar Chart
# -----------------------------

# Group data
tips_by_day = tips.groupby("day")["tip"].sum()

# Plot
plt.figure(figsize=(8, 5))
tips_by_day.plot(kind="bar")

# Labels and title
plt.title("Total Tips Collected by Day")
plt.xlabel("Day")
plt.ylabel("Total Tip Amount")

plt.show()


# -----------------------------
# TASK 2: Seaborn Histogram
# -----------------------------

plt.figure(figsize=(8, 5))

sns.histplot(tips["tip"], bins=20, kde=True)

plt.title("Distribution of Tip Amounts")

plt.show()


# -----------------------------
# TASK 3: Seaborn Scatter Plot
# -----------------------------

plt.figure(figsize=(8, 5))

sns.scatterplot(data=tips, x="total_bill", y="tip", hue="day")

plt.title("Total Bill vs Tip Amount")

plt.show()