import streamlit as st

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

# --------------------------
# Page Configuration
# --------------------------
st.set_page_config(
    page_title="Python Café",
    page_icon="☕",
    layout="centered"
)

# --------------------------
# Header
# --------------------------
st.markdown(
    """
    <div style='text-align: center; padding: 15px;'>
        <h1 style='color: #2c3e50; font-size: 42px;'>Python Café</h1>
        <p style='color: #555; font-size: 18px;'>Welcome! Select your favorite items and place an order.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------
# User Selection
# --------------------------
order_items = []
order_total = 0

st.subheader("Menu")
for item, price in menu.items():
    if st.checkbox(f"{item} — Rs.{price}"):
        order_items.append(item)
        order_total += price

# --------------------------
# Order Summary
# --------------------------
if order_items:
    st.markdown("---")
    st.subheader("Your Order")
    st.write(f"**Items:** {', '.join(order_items)}")
    st.write(f"**Total Bill:** Rs.{order_total}")

# --------------------------
# Checkout
# --------------------------
if st.button("Checkout"):
    if order_total == 0:
        st.warning("You haven’t ordered anything yet!")
    else:
        st.success(f"✅ Order confirmed! Your total is Rs.{order_total}")
