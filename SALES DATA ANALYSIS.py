import pandas as pd
import random

# df = pd.read_csv("SALES DATA.csv")

products = [
    ("Laptop","Electronic"),
    ("AC","Electronic"),
    ("Chair","Furniture"),
    ("TV","Electronic"),
    ("Mobile","Electronic"),
    ("Table","Furniture"),
    ("Printer","Electronic"),
    ("T-shirt","Clothing"),
    ("Backpack","Accessories"),
    ("Jeans","Clothing"),
    ("WaterBottle","Accessories"),
    ("Headphone","Electronic")
]

cities = ["Surat","Patan","Mehsana","Ahmedabad","Baroda","Rajkot"]

data = []

for i in range(1,101):

    product,category = random.choice(products)

    quantity = random.randint(1,10)

    price = random.randint(500,50000)

    sales = price * quantity

    city = random.choice(cities)

    order_date = f"{random.randint(1,28):02d}-{random.randint(1,6):02d}-2026"

    data.append([
        i,
        order_date,
        product,
        category,
        city,
        quantity,
        price,
        sales
    ])

df = pd.DataFrame(data,columns=[
    "Order_ID",
    "Order_Date",
    "Product",
    "Category",
    "City",
    "Quantity",
    "Price",
    "Sales"
])

df.to_csv("SALES DATA.csv", index=False)

# print("Sales Data Created Successfully")
# print(df)


df = pd.read_csv("SALES DATA.csv")

# print(df.head())
# print(df.info())
# print(df.describe())
# print(df.shape)
# print(df.columns)
# print(df.isnull().sum())
# print(df.duplicated().sum())

# print("Sum:",df["Sales"].sum())
# print(df["Sales"].min())
# print(df["Sales"].max())
# print(df["Sales"].mean())

# print(df.groupby("City")["Sales"].sum())
# print(df.groupby("Product")["Sales"].sum())
# # print(df.groupby("Category")["Product"].max())
# print(df.groupby("Category")["Product"].min())
# print(df.groupby("Category")["Sales"].sum())

# print(df.sort_values(by="Sales", ascending=False).head(10))
# print(df.sort_values(by="Sales", ascending=True).head(5))

# print(df[df["Category"] == "Electronic"].head(7))
# print(df[df["Sales"] > 300000])

# print(df.groupby("City")["Sales"].sum().sort_values(ascending=False).head())
# print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head())
# print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))
# print(df.loc[df["Sales"].idxmax()])
# print(df.loc[df["Sales"].idxmin()])

# print(df[(df["Category"] == "Furniture") & (df["Sales"] > 200000)])
# print(df[(df["Category"] == "Accessories") | (df["City"] == "Surat")])

# ---------------------------- CHARTS ---------------------------

# import matplotlib.pyplot as plt

# city_sales = df.groupby("City")["Sales"].sum()

# plt.figure(figsize=(10,6))
# city_sales.plot(kind="bar")
# plt.title("Total Sales By City")
# plt.xlabel("City")
# plt.ylabel("Sales")
# plt.savefig("bar_chart.png")
# plt.show()


# category_sales = df.groupby("Category")["Sales"].sum()

# plt.figure(figsize=(7,7))
# category_sales.plot(kind="pie", autopct="%1.1f%%")
# plt.title("Sales By Category")
# plt.ylabel("")
# plt.savefig("pie_chart.png")
# plt.show()


# plt.figure(figsize=(8,5))
# plt.hist(df["Price"],bins=10)
# plt.title("Price Distribution")
# plt.xlabel("Price")
# plt.ylabel("Frequency")
# plt.savefig("histogram.png")
# plt.show()

# ------------------------------- Business Insights -------------------------------------

# print(df.groupby("City")["Sales"].sum().idxmax())
# print(df.groupby("Product")["Sales"].sum().idxmax())
# print(df.groupby("Category")["Sales"].sum())
# print(df["Price"].mean())
# print(df["Sales"].sum())