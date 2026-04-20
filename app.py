import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Premium E-Commerce Dashboard", layout="wide")

# Dark Theme Style
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.metric-box {
    background: #1c1f26;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("ecommerce_data.csv")

df = load_data()

st.title("📊 Premium E-Commerce Dashboard")
st.markdown("### Real-Time Sales Analytics")

# Sidebar
with st.sidebar:
    st.header("Filters")
    category = st.multiselect("Category", df["category"].unique(), default=df["category"].unique())
    region = st.multiselect("Region", df["region"].unique(), default=df["region"].unique())

df = df[df["category"].isin(category)]
df = df[df["region"].isin(region)]

# KPIs
orders = len(df)
revenue = df["revenue"].sum()
avg = df["revenue"].mean()
qty = df["quantity"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Orders", orders)
c2.metric("Revenue", f"₹{int(revenue)}")
c3.metric("Avg Order", f"₹{int(avg)}")
c4.metric("Quantity", qty)

# Charts
st.subheader("Revenue by Category")
cat = df.groupby("category")["revenue"].sum().reset_index()
fig1 = px.bar(cat, x="category", y="revenue", color="category", template="plotly_dark")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Revenue by Region")
reg = df.groupby("region")["revenue"].sum().reset_index()
fig2 = px.pie(reg, values="revenue", names="region", template="plotly_dark")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Price vs Revenue")
fig3 = px.scatter(df, x="price", y="revenue", color="category",
                  size="quantity", template="plotly_dark")
st.plotly_chart(fig3, use_container_width=True)

# Table
st.subheader("Data Table")
st.dataframe(df)

# Download
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Report", csv, "report.csv", "text/csv")

st.markdown("---")
st.markdown("## ✨ Created by Karthik Yadav")