import pandas as pd

df = pd.read_excel("sample data.xlsx")

df.columns = df.columns.str.strip()

print(df.head())

print(df.info())

print(df.describe())

print(df.isnull().sum())

print(df.isnull().sum().sum())

df["Discount Band"] = df["Discount Band"].fillna(df["Discount Band"].mode()[0])

print(df.isnull().sum())

print(df.isnull().sum().sum())

print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print(df.duplicated().sum())

country_sales = df.groupby("Country")["Sales"].sum()

print(country_sales)

product_profit = df.groupby("Product")["Profit"].sum()

print(product_profit)

segment_sales = df.groupby("Segment")["Sales"].sum()

print(segment_sales)

monthly_sales = df.groupby("Month Name")["Sales"].sum()

print(monthly_sales)

year_profit = df.groupby("Year")["Profit"].sum()

print(year_profit)





from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

print("executed successfully")

X = df[["Units Sold", "Profit"]]
y = df["Sales"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)
y_pred = model.predict(X_test)


print("Mean Squared Error:", mean_squared_error(y_test, y_pred))

print("R2 Score:", r2_score(y_test, y_pred))








































