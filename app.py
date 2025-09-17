import streamlit as st

# Menu
menu = {
    'Pizza': 150,
    'Burger': 100,
    'Pasta': 80,
    'Salad': 60,
    'Coffee': 130,
}

st.title("🍽️ Python Café")
st.write("Welcome! Please select the items you’d like to order:")

# User selection
order_items = []
order_total = 0

# Display checkboxes for menu items
for item, price in menu.items():
    if st.checkbox(f"{item} - Rs.{price}"):
        order_items.append(item)
        order_total += price

# Show the current order
if order_items:
    st.subheader("Your Order:")
    st.write(", ".join(order_items))
    st.write(f"**Total: Rs.{order_total}**")

# Checkout button
if st.button("Checkout"):
    if order_total == 0:
        st.warning("You haven’t ordered anything yet!")
    else:
        st.success(
            f"✅ Order confirmed!\n\nItems: {', '.join(order_items)}\nTotal Bill: Rs.{order_total}"
        )
