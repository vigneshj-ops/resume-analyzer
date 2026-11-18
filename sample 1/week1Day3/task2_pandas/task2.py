
import pandas as pd

df = pd.read_csv("employees.csv")

print(df)


print(df.head())


df.info()


print(df.describe())

print("Employee Names:")
print(df["name"])

print("Employee Names and Salaries:")
print(df[["name", "salary"]])

chennai = df.loc[df["city"] == "Chennai", "name"]
print("Chennai:", ", ".join(chennai))

print("Data Slice:")
print(df.iloc[0:3, 1:3])

salary_filter = df[df["salary"] > 50000]
print("\nSalary above 50000:", len(salary_filter), "employees")


it_employees = df[df["department"] == "IT"]
print("IT department:", ", ".join(it_employees["name"]))
print("IT employee count:", len(it_employees))

print("----------------------------------------")

chennai = df.loc[df["city"] == "Chennai", "name"]
print("Chennai:", ", ".join(chennai))

salary = df[df["salary"] > 50000]
print("Salary above 50000:", len(salary), "employees")

it = df.loc[df["department"] == "IT", "name"]
print("IT department:", ", ".join(it))
