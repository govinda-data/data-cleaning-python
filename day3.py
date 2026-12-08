import pandas as pd

# Messy data banate hain (jaisa client bhejta hai)
data = """name,city,price
Ali,Karachi,1200
Sara,Lahore,
Ali,Karachi,1200
 Bilal ,karachi,3500
Hina,LAHORE,500
"""
with open("messy.csv", "w") as f:
    f.write(data)

# CSV padhna
df = pd.read_csv("messy.csv")
print("--- Original (messy) ---")
print(df)

# Safai
df["name"] = df["name"].str.strip()            # extra spaces hatao
df["city"] = df["city"].str.strip().str.title()  # city ka format ek jaisa karo
df = df.drop_duplicates()                      # duplicate rows hatao
df["price"] = df["price"].fillna(0).astype(int)  # khali price ko 0 karo

print("--- Clean ---")
print(df)

# Saaf file save karo
df.to_csv("clean.csv", index=False)
print("clean.csv ban gayi")