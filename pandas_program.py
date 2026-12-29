import pandas as pd

# Creating DataFrame
data = {
    'Name': ['Amit', 'Neha', 'Ravi', 'Priya'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 90, 78, 92]
}

df = pd.DataFrame(data)

# 1. head()
print("Head():\n", df.head())

# 2. tail()
print("\nTail():\n", df.tail())

print("\nInfo():")
df.info()

# 4. describe()
print("\nDescribe():\n", df.describe())

# 5. shape
print("\nShape:", df.shape)

# 6. columns
print("\nColumns:", df.columns)

# 7. mean()
print("\nMean Marks:", df['Marks'].mean())

# 8. max()
print("Maximum Marks:", df['Marks'].max())

# 9. min()
print("Minimum Marks:", df['Marks'].min())
