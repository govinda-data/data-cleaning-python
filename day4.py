import pandas as pd

# Messy Excel file banate hain (jaisa client bhejta hai)
raw = pd.DataFrame({
    "name": ["Ali", "Sara", "Ali", " Bilal ", "Hina", "Usman"],
    "city": ["Karachi", "Lahore", "Karachi", "karachi", "LAHORE", "Karachi"],
    "price": [1200, None, 1200, 3500, 500, 800],
})
raw.to_excel("messy.xlsx", index=False)

# Excel padhna
df = pd.read_excel("messy.xlsx")
print("--- Original ---")
print(df)

# Safai
df["name"] = df["name"].str.strip()
df["city"] = df["city"].str.strip().str.title()
df = df.drop_duplicates()
df["price"] = df["price"].fillna(0).astype(int)
df = df.reset_index(drop=True)   # numbers 0,1,2... dobara theek karo

print("--- Clean ---")
print(df)

# Summary: har city ka total aur kitne orders
summary = df.groupby("city")["price"].agg(["sum", "count"]).reset_index()
summary.columns = ["City", "Total Sales", "Orders"]
print("--- Summary ---")
print(summary)

# Ek Excel file mein 2 sheets save karo
with pd.ExcelWriter("report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Clean Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
print("report.xlsx ban gayi")