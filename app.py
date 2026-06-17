from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import pandas as pd
import os
import secrets

from analytics import *

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Remove duplicates
    df = df.drop_duplicates()

    # Remove fully empty rows
    df = df.dropna(how="all")

    # Clean column names
    df.columns = df.columns.astype(str).str.strip()

    # Numeric columns
    numeric_cols = df.select_dtypes(include=["number"]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    # Text columns
    text_cols = df.select_dtypes(include=["object"]).columns
    for col in text_cols:
        df[col] = df[col].fillna("Unknown")

    return df


@app.route("/")
def home():
    return render_template("index.html")




@app.route("/login")
def login_page():
    return render_template("login.html")


@app.route("/signup")
def signup_page():
    return render_template("signup.html")


@app.route("/signup", methods=["POST"])
def signup():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users(username,password)
        VALUES(?,?)
        """,
        (username, password),
    )

    conn.commit()
    conn.close()

    return render_template("login.html")


@app.route("/validate_login", methods=["POST"])
def validate_login():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE username=?
          AND password=?
        """,
        (username, password),
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return render_template("upload.html")

    return "Invalid Username or Password", 401


@app.route("/upload", methods=["GET"])
def upload_page():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    try:
        file = request.files.get("csv_file")
        if not file or file.filename == "":
            return "No file selected", 400

        df = pd.read_csv(file)

        # Normalize column names
        df.columns = (
        df.columns.astype(str)
            .str.strip()
            .str.lower()
            .str.replace(" ", "", regex=False)
            .str.replace("_", "", regex=False)
        )

        df = clean_data(df)

        conn = sqlite3.connect("sales.db")
        df.to_sql("sales", conn, if_exists="replace", index=False)
        conn.commit()
        conn.close()

        table = df.to_html(classes="table", index=False)
        return render_template("dataset.html", table=table)

    except Exception as e:
        return f"Error: {str(e)}", 500


@app.route("/show_dataset")
def show_dataset():
    conn = sqlite3.connect("sales.db")
    try:
        df = pd.read_sql_query("SELECT * FROM sales", conn)
    except Exception:
        conn.close()
        # Fallback to dataset.html (which exists) instead of missing template.
        return render_template("dataset.html", table=None)

    table = df.to_html(classes="table", index=False)
    conn.close()

    # Reuse dataset.html since show_dataset.html is not present.
    return render_template("dataset.html", table=table)



@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("sales.db")

    try:
        df = pd.read_sql_query(
            "SELECT * FROM sales",
            conn
        )

    except Exception:

        conn.close()

        return redirect(
            url_for("upload_page")
        )

    columns = df.columns.tolist()

    sales_col = get_column(columns, "sales")
    profit_col = get_column(columns, "profit")

    region_col = get_column(columns, "region")
    city_col = get_column(columns, "city")
    category_col = get_column(columns, "category")
    product_col = get_column(columns, "product")
    date_col = get_column(columns, "date")
    customer_col = get_column(columns, "customer")
    country_col = get_column(columns, "country")
    quantity_col = get_column(columns, "quantity")

    total_sales = None
    total_profit = None

    if sales_col:

        sales_query = total_sales_query(
            sales_col
        )

        total_sales = pd.read_sql_query(
            sales_query,
            conn
        ).iloc[0, 0]

    if profit_col:

        profit_query = total_profit_query(
            profit_col
        )

        total_profit = pd.read_sql_query(
            profit_query,
            conn
        ).iloc[0, 0]

    # -------------------------
    # REGION DATA
    # -------------------------

    region_labels = []
    region_sales = []

    if region_col and sales_col:

        region_df = pd.read_sql_query(
            region_sales_query(
                region_col,
                sales_col
            ),
            conn
        )

        region_labels = region_df.iloc[:, 0].tolist()
        region_sales = region_df.iloc[:, 1].tolist()

    # -------------------------
    # CITY DATA
    # -------------------------

    city_labels = []
    city_sales = []

    if city_col and sales_col:

        city_df = pd.read_sql_query(
            city_sales_query(
                city_col,
                sales_col
            ),
            conn
        )

        city_labels = city_df.iloc[:, 0].tolist()
        city_sales = city_df.iloc[:, 1].tolist()

    # -------------------------
    # CATEGORY DATA
    # -------------------------

    category_labels = []
    category_sales = []

    if category_col and sales_col:

        category_df = pd.read_sql_query(
            category_sales_query(
                category_col,
                sales_col
            ),
            conn
        )

        category_labels = category_df.iloc[:, 0].tolist()
        category_sales = category_df.iloc[:, 1].tolist()

    # -------------------------
    # PRODUCT DATA
    # -------------------------

    product_labels = []
    product_sales = []

    if product_col and sales_col:

        product_df = pd.read_sql_query(
            product_sales_query(
                product_col,
                sales_col
            ),
            conn
        )

        product_labels = product_df.iloc[:, 0].tolist()
        product_sales = product_df.iloc[:, 1].tolist()


    # COUNTRY DATA

    country_labels = []
    country_sales = []

    if country_col and sales_col:
        country_df = pd.read_sql_query(
            country_sales_query(
                country_col,
                sales_col
            ),
            conn
        )

        country_labels = country_df.iloc[:, 0].tolist()
        country_sales = country_df.iloc[:, 1].tolist()



# CUSTOMER DATA

    customer_labels = []
    customer_sales = []

    if customer_col and sales_col:

     customer_df = pd.read_sql_query(
        customer_sales_query(
            customer_col,
            sales_col
        ),
        conn
    )

    customer_labels = customer_df.iloc[:,0].tolist()
    customer_sales = customer_df.iloc[:,1].tolist()


# QUANTITY DATA

    quantity_labels = []
    quantity_values = []

    if product_col and quantity_col:

     quantity_df = pd.read_sql_query(
        quantity_by_product_query(
            product_col,
            quantity_col
        ),
        conn
    )

    quantity_labels = quantity_df.iloc[:,0].tolist()
    quantity_values = quantity_df.iloc[:,1].tolist()



    # -------------------------
    # MONTHLY DATA
    # -------------------------

    month_labels = []
    month_sales = []

    if date_col and sales_col:

        month_df = pd.read_sql_query(
            monthly_sales_query(
                date_col,
                sales_col
            ),
            conn
        )

        month_labels = month_df.iloc[:, 0].tolist()
        month_sales = month_df.iloc[:, 1].tolist()

    # -------------------------
    # KPI DATA
    # -------------------------

    total_records = len(df)
    total_columns = len(columns)

    # -------------------------
    # AVAILABLE ANALYTICS
    # -------------------------

    available_analytics = []
    missing_analytics = []

    if region_col:
        available_analytics.append(
            "Region Analysis"
        )
    else:
        missing_analytics.append(
            "Region Analysis"
        )

    if city_col:
        available_analytics.append(
            "City Analysis"
        )
    else:
        missing_analytics.append(
            "City Analysis"
        )

    if category_col:
        available_analytics.append(
            "Category Analysis"
        )
    else:
        missing_analytics.append(
            "Category Analysis"
        )

    if product_col:
        available_analytics.append(
            "Product Analysis"
        )
    else:
        missing_analytics.append(
            "Product Analysis"
        )

    if date_col:
        available_analytics.append(
            "Monthly Sales Trend"
        )
    else:
        missing_analytics.append(
            "Monthly Sales Trend"
        )

    if profit_col:
        available_analytics.append(
            "Profit Analysis"
        )
    else:
        missing_analytics.append(
            "Profit Analysis"
        )

    conn.close()

    return render_template(

        "dashboard.html",

        total_sales=total_sales,
        total_profit=total_profit,

        total_records=total_records,
        total_columns=total_columns,

        columns=columns,

        available_analytics=available_analytics,
        missing_analytics=missing_analytics,

        region_labels=region_labels,
        region_sales=region_sales,

        city_labels=city_labels,
        city_sales=city_sales,

        category_labels=category_labels,
        category_sales=category_sales,

        product_labels=product_labels,
        product_sales=product_sales,

        month_labels=month_labels,
        month_sales=month_sales,

        country_labels=country_labels,
        country_sales=country_sales,


        customer_labels=customer_labels,
        customer_sales=customer_sales,

        quantity_labels=quantity_labels,
        quantity_values=quantity_values
    )


