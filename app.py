import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Dashboard", layout="wide")

st.title("📊 Data Analytics Dashboard")

page = st.sidebar.selectbox("Оберіть задачу", [
    "Фінанси компаній",
    "Економіка України",
    "E-commerce"
])

# -------------------------
# 1. Financial Analysis
# -------------------------
if page == "Фінанси компаній":
    df = pd.read_csv("data/companies_financials.csv")

    df["profit"] = df["revenue"] - df["expenses"]
    df["liquidity"] = df["assets"] / df["liabilities"]
    df["profitability"] = df["profit"] / df["revenue"]

    industry = st.selectbox("Галузь", df["industry"].unique())
    filtered = df[df["industry"] == industry]

    st.dataframe(filtered)

    st.subheader("Динаміка прибутку")
    fig, ax = plt.subplots()
    for company in filtered["company"].unique():
        sub = filtered[filtered["company"] == company]
        ax.plot(sub["year"], sub["profit"], label=company)
    ax.legend()
    st.pyplot(fig)

# -------------------------
# 2. Ukraine Economy
# -------------------------
elif page == "Економіка України":
    df = pd.read_csv("data/ukraine_macro.csv")

    st.dataframe(df)

    st.subheader("Кореляція")
    st.write(df.corr(numeric_only=True))

    st.subheader("ВВП")
    st.line_chart(df["gdp"])

    df["forecast"] = df["gdp"].rolling(3).mean()
    st.subheader("Прогноз ВВП")
    st.line_chart(df[["gdp", "forecast"]])

# -------------------------
# 3. E-commerce
# -------------------------
elif page == "E-commerce":
    df = pd.read_csv("data/ecommerce_sales.csv")

    df["revenue"] = df["quantity"] * df["price"]

    st.dataframe(df)

    st.subheader("Продажі по регіонах")
    st.bar_chart(df.groupby("region")["revenue"].sum())

    st.subheader("Pareto аналіз")
    pareto = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    st.bar_chart(pareto)
