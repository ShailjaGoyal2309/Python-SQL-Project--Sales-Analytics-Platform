COLUMN_MAPPINGS = {

    "sales": [
        "sales",
        "salesamount",
        "revenue",
        "amount",
        "totalsales",
        "salevalue",
        "grosssales",
        "income"
    ],

    "profit": [
        "profit",
        "netprofit",
        "grossprofit",
        "margin",
        "earnings"
    ],

    "city": [
        "city",
        "cityname",
        "customercity",
        "deliverycity",
        "shipcity"
    ],

    "region": [
        "region",
        "state",
        "area",
        "zone",
        "territory",
        "district"
    ],

    "country": [
        "country",
        "nation",
        "countryname"
    ],

    "date": [
        "date",
        "orderdate",
        "order_date",
        "invoicedate",
        "transactiondate",
        "purchasedate",
        "salesdate"
    ],

    "product": [
        "product",
        "productname",
        "item",
        "itemname",
        "producttitle"
    ],

    "category": [
        "category",
        "productcategory",
        "itemcategory",
        "department"
    ],

    "customer": [
        "customer",
        "customername",
        "client",
        "clientname",
        "buyer"
    ],

    "quantity": [
        "quantity",
        "qty",
        "units",
        "itemsold"
    ],

    "discount": [
        "discount",
        "discountamount",
        "rebate"
    ]
}


def get_column(columns, column_type):

    possible_names = COLUMN_MAPPINGS.get(
        column_type,
        []
    )

    for col in columns:

        clean_col = (
            col.lower()
            .replace(" ", "")
            .replace("_", "")
        )

        if clean_col in possible_names:
            return col

    return None


def total_sales_query(sales_col):

    return f"""
    SELECT
        SUM({sales_col}) AS total_sales
    FROM sales
    """


def total_profit_query(profit_col):

    return f"""
    SELECT
        SUM({profit_col}) AS total_profit
    FROM sales
    """


def total_records_query():

    return """
    SELECT COUNT(*) AS total_records
    FROM sales
    """


def region_sales_query(region_col, sales_col):

    return f"""
    SELECT
        {region_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {region_col}
    ORDER BY total_sales DESC
    """


def city_sales_query(city_col, sales_col):

    return f"""
    SELECT
        {city_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {city_col}
    ORDER BY total_sales DESC
    """


def country_sales_query(country_col, sales_col):

    return f"""
    SELECT
        {country_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {country_col}
    ORDER BY total_sales DESC
    """


def category_sales_query(category_col, sales_col):

    return f"""
    SELECT
        {category_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {category_col}
    ORDER BY total_sales DESC
    """


def product_sales_query(product_col, sales_col):

    return f"""
    SELECT
        {product_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {product_col}
    ORDER BY total_sales DESC
    LIMIT 10
    """


def customer_sales_query(customer_col, sales_col):

    return f"""
    SELECT
        {customer_col},
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY {customer_col}
    ORDER BY total_sales DESC
    LIMIT 10
    """


def monthly_sales_query(date_col, sales_col):

    return f"""
    SELECT
        substr({date_col},1,7) AS month,
        SUM({sales_col}) AS total_sales
    FROM sales
    GROUP BY month
    ORDER BY month
    """


def quantity_by_product_query(product_col, quantity_col):

    return f"""
    SELECT
        {product_col},
        SUM({quantity_col}) AS total_quantity
    FROM sales
    GROUP BY {product_col}
    ORDER BY total_quantity DESC
    LIMIT 10
    """


def discount_analysis_query(discount_col):

    return f"""
    SELECT
        AVG({discount_col}) AS average_discount
    FROM sales
    """


def sales_profit_query(sales_col, profit_col):

    return f"""
    SELECT
        SUM({sales_col}) AS total_sales,
        SUM({profit_col}) AS total_profit
    FROM sales
    """