import pandas as pd

print("---Exercise 1---")

# Load the data from the CSV file
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Issue 1: I see that there are many missing values in various columns 
# Issue 2: The unit price is a string instead of a float, which can cause issues when performing calculations
# Issue 3: Quantity sold is a float, it should be whole numbers since you can't sell a fraction of a product

print("---Exercise 2---")
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")
print(df.columns)

print("---Exercise 3---")
#quantity sold is the numeric column that has few missing values, so we can fill those missing with the mean. 
print(f"Before: {df.shape}")
df = df.dropna(subset=["order_id", "order_date"])
mean = df["quantity_sold"].mean()
df["quantity_sold"] = df["quantity_sold"].fillna(mean)
print(df.isnull().sum()) #can see that quantity_sold has no missing values now

print("---Exercise 4---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("NaT count:", df["order_date"].isna().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "").str.replace(",", "").astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"]* df["quantity_sold"]).round(2)
print(df.dtypes)

print("---Exercise 5---")
print(f"Before: {df.shape}")
print(df.duplicated().sum()) # check for duplicates
df = df.drop_duplicates() #drop the duplicate rows
print(f"After: {df.shape}")

print("---Exercise 6---")
print(df.describe())
#Two statistics that are suspicious is the very high negative unit price and the maximum quantity sold.
# The negative unit price is likely a refunded item, and the negative amount shows what is owed back to the customer. So, we'll keep that row in the dataset 
# The maximum quantity sold is likely a data entry error or placeholder, as it is unlikely that a customer would purchase that many items at once.
df = df[df["quantity_sold"] != 9999] #remove the row with quantity sold of 9999 because its placeholders not a real order.
print(df.shape)

print("---Exercise 7---")
df.to_csv("data/clean_sales.csv", index=False)
check = pd.read_csv("data/clean_sales.csv")
check.info()
check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check.info()