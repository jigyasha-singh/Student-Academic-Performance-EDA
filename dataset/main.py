import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt


df = pd.read_csv("dataset/student-por.csv", sep=";")

print(df.shape)
print(df.head())  # upr knrows
print(df.tail()) # neeche ki rows 
print(df.info())  # about datatypoe and info
print(df.describe())
print(df.dtypes)

print(df.columns.to_list)
print(df.columns)

# Numerical columns
numerical_cols = df.select_dtypes(include=np.number).columns

print("Numerical Columns:")
print(numerical_cols.tolist())

# Categorical columns
categorical_cols = df.select_dtypes(include="object").columns

print("\nCategorical Columns:")
print(categorical_cols.tolist())

print("\nTotal Numerical Columns:", len(numerical_cols))
print("Total Categorical Columns:", len(categorical_cols))
print(df.mean(numeric_only= True))
print(df.median(numeric_only= True))
print(df.std(numeric_only= True))
print("\n--- CATEGORICAL ANALYSIS ---")

print(df["sex"].value_counts())

print("\nSchool Distribution:")
print(df["school"].value_counts())

print("\nAddress Distribution:")
print(df["address"].value_counts())
print("\n--- GRADE ANALYSIS ---")

print("Average Grade:", df["G3"].mean())
print("Median Grade:", df["G3"].median())
print("Highest Grade:", df["G3"].max())
print("Lowest Grade:", df["G3"].min())
print("Grade Distribution:")
print(df["G3"].value_counts().sort_index()) #agr hume decnding me krna hai to ascending = false
print(df["G3"].value_counts().sort_index())
grade_counts = df["G3"].value_counts().sort_index()

plt.bar(grade_counts.index, grade_counts.values)

'''plt.xlabel("Final Grades")
plt.ylabel("Number of Students")
plt.title("Student Final Grade Distribution")

plt.show()'''


plt.figure(figsize=(8, 5))

plt.hist(df["age"], bins=10, edgecolor="black")

plt.xlabel("Age")
plt.ylabel("Number of Students")
plt.title("Student Age Distribution")

plt.show()
plt.figure(figsize=(8, 5))

plt.boxplot(df["G3"])

plt.title("Final Grade Distribution")
plt.ylabel("Final Grades")

plt.show()