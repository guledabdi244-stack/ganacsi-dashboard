import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Ganacsi Dashboard", layout="wide")

st.title("🏪 Ganacsi Dashboard Interactive")

# User Type
user_type = st.radio("User Type:", ["Free", "Premium"])

# Number of products
num_products = st.slider("Tirada Alaabo:", 1, 20, 3)

data = []

st.subheader("Ku dar Alaabada")

for i in range(num_products):
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        name = st.text_input(f"Magaca {i+1}", f"Alaabta {i+1}")

    with col2:
        buy = st.number_input(f"Iibsiga {i+1}", min_value=0.0, value=10.0)

    with col3:
        sell = st.number_input(f"Iibka {i+1}", min_value=0.0, value=15.0)

    with col4:
        qty = st.number_input(f"Tirada {i+1}", min_value=1, value=100)

    profit = (sell - buy) * qty

    data.append({
        "Alaabta": name,
        "Qiimaha Iibsiga": buy,
        "Qiimaha Iibka": sell,
        "Tirada": qty,
        "Faa’iido": profit
    })

df = pd.DataFrame(data)

st.subheader("📊 Natiijooyinka")

total_revenue = (df["Qiimaha Iibka"] * df["Tirada"]).sum()
total_cost = (df["Qiimaha Iibsiga"] * df["Tirada"]).sum()
total_profit = df["Faa’iido"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Cost", f"${total_cost:,.2f}")
col3.metric("Total Profit", f"${total_profit:,.2f}")

st.subheader("📈 Faa’iido Chart")

fig, ax = plt.subplots()
ax.bar(df["Alaabta"], df["Faa’iido"])
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("📋 Details")
st.dataframe(df)

if user_type == "Premium":
    st.subheader("🚀 Premium Analytics")
    avg_margin = ((df["Qiimaha Iibka"] - df["Qiimaha Iibsiga"]) / df["Qiimaha Iibsiga"] * 100).mean()
    st.metric("Average Margin %", f"{avg_margin:.1f}%")