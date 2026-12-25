import streamlit as st
#create a sales analysis dashboard title
st.title("Sales Analysis Dashboard 🪟🪟")
#create a sales analysis dashboard description/write
st.write("This dashboard provides insights into sales performance, trends, and key metrics to help drive business decisions.")
#create a heading
st.header("Sales Performance Overview ")
#display success messaege
st.success("✔️✔️✔️ APP created successfully!!!")
#create a number on display
st.metric(label="Total Sales", value="₹12,00,000", delta="+5%")
