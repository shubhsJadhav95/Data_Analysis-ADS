from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    df = pd.read_csv("sales_data.csv")

    # Revenue calculation
    df["Revenue"] = df["Quantity"] * df["Price"]

    total_revenue = df["Revenue"].sum()

    product_revenue = df.groupby("Product")["Revenue"].sum()
    best_product = product_revenue.idxmax()

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month
    monthly_sales = df.groupby("Month")["Revenue"].sum()

    return render_template(
        "index.html",
        total_revenue=total_revenue,
        best_product=best_product,
        tables=df.to_html(classes="table", index=False),
        monthly_sales=monthly_sales.to_dict()
    )

if __name__ == "__main__":
    app.run(debug=True)
