import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="AI Dynamic Pricing Dashboard",
    page_icon="💰",
    layout="wide"
)

# ---------------------------------
# LOAD MODEL
# ---------------------------------

try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

except Exception:
    st.error(
        "model.pkl not found. Run train_model.py first."
    )
    st.stop()

# ---------------------------------
# HEADER
# ---------------------------------

st.title(
    "💰 AI Dynamic Pricing Dashboard"
)

st.write(
"""
Machine Learning based recommendation system
for business pricing decisions.
"""
)

st.divider()

# ---------------------------------
# INPUTS
# ---------------------------------

st.sidebar.title(
"📋 Business Parameters"
)

product = st.sidebar.selectbox(
"Product Category",
[
"Electronics",
"Food Delivery",
"Fashion",
"Groceries",
"Accessories"
]
)

demand = st.sidebar.select_slider(
"Current Demand",

options=[
"Very Low",
"Low",
"Medium",
"High",
"Very High"
]
)

weather = st.sidebar.selectbox(
"Weather Condition",

[
"Sunny",
"Cloudy",
"Rainy",
"Storm"
]
)

competitor = st.sidebar.slider(
"Competitor Price (₹)",

1000,
15000,
6000
)

stock = st.sidebar.selectbox(
"Inventory Status",

[
"Very Low",
"Low",
"Normal",
"High"
]
)

time = st.sidebar.selectbox(
"Selling Period",

[
"Morning",
"Afternoon",
"Evening",
"Night"
]
)

# ---------------------------------
# MAP INPUTS
# ---------------------------------

demand_map = {
"Very Low":1,
"Low":3,
"Medium":5,
"High":8,
"Very High":10
}

weather_map = {
"Sunny":0,
"Cloudy":1,
"Rainy":2,
"Storm":3
}

stock_map = {
"Very Low":20,
"Low":40,
"Normal":70,
"High":100
}

time_map = {
"Morning":9,
"Afternoon":14,
"Evening":19,
"Night":22
}

demand_num = demand_map[demand]
weather_num = weather_map[weather]
stock_num = stock_map[stock]
time_num = time_map[time]

# ---------------------------------
# DASHBOARD METRICS
# ---------------------------------

c1, c2, c3 = st.columns(3)

c1.metric(
"Demand",
demand
)

c2.metric(
"Inventory",
stock
)

c3.metric(
"Competitor Price",
f"₹{competitor:,}"
)

st.divider()

# ---------------------------------
# PREDICTION
# ---------------------------------

if st.button(
"🚀 Generate Recommendation"
):

    input_df = pd.DataFrame(
[[
demand_num,
weather_num,
competitor,
stock_num,
time_num
]],

columns=[
"demand",
"weather",
"competitor_price",
"stock",
"time"
]

)

    prediction = model.predict(
input_df
)[0]

# ---------------------------------
# RESULT
# ---------------------------------

    st.success(
f"""
Recommended Selling Price

₹{prediction:,.2f}
"""
)

# ---------------------------------
# BUSINESS INSIGHTS
# ---------------------------------

    st.subheader(
"📈 Business Insights"
)

    insights=[]

    if demand_num >= 8:

        insights.append(
"""
🔥 High demand detected.

Premium pricing opportunity available.
"""
)

    elif demand_num <= 3:

        insights.append(
"""
📉 Demand is lower.

Competitive pricing may improve conversion.
"""
)

    if stock_num <= 40:

        insights.append(
"""
📦 Inventory is limited.

Avoid deep discounts.
"""
)

    elif stock_num >= 70:

        insights.append(
"""
📦 Inventory levels are healthy.

Volume-based pricing is possible.
"""
)

    if competitor >= 9000:

        insights.append(
f"""
💰 Competitor price: ₹{competitor:,}

Premium positioning possible.
"""
)

    elif competitor <= 4000:

        insights.append(
f"""
🏷 Competitor price: ₹{competitor:,}

Competitive pricing may help.
"""
)

    if weather == "Rainy":

        insights.append(
"""
🌧 Weather could reduce customer traffic.
"""
)

    if weather == "Storm":

        insights.append(
"""
⛈ Demand volatility may increase.
"""
)

    if time == "Evening":

        insights.append(
"""
🌇 Evening often supports stronger activity.
"""
)

    for msg in insights:

        st.info(
msg
)

# ---------------------------------
# GRAPH
# ---------------------------------

    st.subheader(
"📊 Competitor Price vs Recommended Price"
)

    x=[]

    y=[]

    start=max(
1000,
competitor-3000
)

    end=min(
15000,
competitor+3000
)

    for cp in range(
start,
end+1,
1000
):

        temp=pd.DataFrame(
[[
demand_num,
weather_num,
cp,
stock_num,
time_num
]],

columns=[
"demand",
"weather",
"competitor_price",
"stock",
"time"
]

)

        pred=model.predict(
temp
)[0]

        x.append(cp)

        y.append(pred)

    fig,ax=plt.subplots(
figsize=(8,5)
)

    ax.plot(
x,
y,
marker="o",
linewidth=3
)

    ax.set_xlabel(
"Competitor Price (₹)"
)

    ax.set_ylabel(
"Recommended Price (₹)"
)

    ax.set_title(
"Model Pricing Sensitivity"
)

    st.pyplot(
fig
)

    st.caption(
"""
Graph generated from actual model predictions.
"""
)

# ---------------------------------
# SUMMARY
# ---------------------------------

    st.success(
f"""
Final Recommendation

Suggested Price → ₹{prediction:,.0f}
"""
)

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
"""
Built using:
Python • Pandas • NumPy •
Matplotlib • Scikit-learn • Streamlit
"""
)













































































































































































































































































































































































































































































































































































































































