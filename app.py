import streamlit as st

# --------------------------
# Custom CSS Styling
# --------------------------
st.markdown("""
    <style>
    /* Background gradient */
    .stApp {
        background: linear-gradient(135deg, #f8f9fa, #e9ecef);
        font-family: 'Segoe UI', sans-serif;
    }
    /* Title */
    h1 {
        color: #2c3e50;
        text-align: center;
        font-size: 40px !important;
        margin-bottom: 20px;
    }
    /* Subheaders */
    h3 {
        color: #34495e;
        margin-top: 20px;
    }
    /* Checkbox labels */
    label {
        font-size: 18px !important;
        color: #2c3e50 !important;
    }
    /* Buttons */
    div.stButton > button {
        background-color: #2c3e50;
        color: white;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 18px;
        border: none;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #1abc9c;
        color: white;
    }
    /* Order summary box */
    .order-box {
        background-color: #ffffff;
        border: 2px solid #1abc9c;
        border-radius: 10px;
        padding: 15px;
        margin-top: 20px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# --------------------------
# Café Menu
# --------------------------
menu = {
    'Pizza': 150,
    'Burger': 100,
    'Pasta': 80,
    'Salad': 60,
    'Coffee': 130,
}

st.title("Python Café")

st.write("Welcome to our café! Please select your items below:")

# --------------------------
# User Selection
# --------------------------
order_items = []
order_total = 0

for item, price in menu.items():
    if st.checkbox(f"{item} — Rs.{price}"):
        order_items.append(item)
        order_total += price

# --------------------------
# Show Current Order
# --------------------------
if order_items:
    st.markdown(
        f"""
        <div class="order-box">
            <h3>Your Order</h3>
            <p><b>Items:</b> {", ".join(order_items)}</p>
            <p><b>Total:</b> Rs.{order_total}</p>
        </div>
        """, unsafe_allow_html=True
    )

# --------------------------
# Checkout Button
# --------------------------
if st.button("Checkout"):
    if order_total == 0:
        st.warning("You haven’t ordered anything yet!")
    else:
        st.success(f"Order confirmed! Your total bill is Rs.{order_total}")
