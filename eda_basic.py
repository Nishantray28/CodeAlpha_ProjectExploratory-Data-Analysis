import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student_ID": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [78, 85, 62, 90, 55, 88, 72, 95],
    "Hours_Studied": [5, 6, 3, 7, 2, 6, 4, 8]
}

df = pd.DataFrame(data)

print("DATASET")
print(df)

print("\nDATA TYPES")
print(df.dtypes)

print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nCHECK FOR MISSING VALUES")
print(df.isnull().sum())

plt.hist(df["Marks"])
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Distribution of Marks")
plt.show()

plt.scatter(df["Hours_Studied"], df["Marks"])
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Hours Studied vs Marks")
plt.show()
