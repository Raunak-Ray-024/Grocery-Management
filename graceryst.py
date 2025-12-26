import streamlit as st
from pathlib import Path
import json

# Grocery class
class Grocery:
    database = 'database.json'
    data = []

    # Load data from JSON
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs)
        else:
            st.warning("Database file not found. Starting with empty data.")
    except Exception as err:
        st.error(f"An error occurred: {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    def product_details(self, product_id, product_name, price, quantity, expiry):
        d = {
            "product_id": product_id,
            "product_name": product_name,
            "price": price,
            "quantity": quantity,
            "expiry": expiry,
            "total_amount": 0
        }
        Grocery.data.append(d)
        Grocery.__update()
        st.success("Product added successfully!")

    def update_product(self, product_id, price, quantity, expiry):
        user_data = [i for i in Grocery.data if i['product_id'] == product_id]
        if not user_data:
            st.error("Invalid Product ID!")
        else:
            user_data[0]['price'] = price
            user_data[0]['quantity'] = quantity
            user_data[0]['expiry'] = expiry
            Grocery.__update()
            st.success("Product updated successfully!")

    def view_details(self, product_id):
        user_data = [i for i in Grocery.data if i['product_id'] == product_id]
        if not user_data:
            st.error("Invalid Product ID!")
        else:
            st.write(user_data[0])

    def delete_product(self, product_id):
        user_data = [i for i in Grocery.data if i['product_id'] == product_id]
        if not user_data:
            st.error("Invalid Product ID!")
        else:
            Grocery.data = [i for i in Grocery.data if i['product_id'] != product_id]
            Grocery.__update()
            st.success("Product deleted successfully!")

    def total_amount(self, product_id):
        user_data = [i for i in Grocery.data if i['product_id'] == product_id]
        if not user_data:
            st.error("Invalid Product ID!")
        else:
            price = user_data[0]["price"]
            quantity = user_data[0]["quantity"]
            total_amount = price * quantity
            user_data[0]['total_amount'] = total_amount
            Grocery.__update()
            st.success(f"Total Amount = {total_amount} Rs.")


# Streamlit UI
st.title("Grocery Management System")

user = Grocery()

menu = ["Add Product", "Update Product", "View Product", "Delete Product", "Calculate Total Amount"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Product":
    st.subheader("Add New Product")
    product_id = st.number_input("Product ID", min_value=1, step=1)
    product_name = st.text_input("Product Name")
    price = st.number_input("Price", min_value=0, step=1)
    quantity = st.number_input("Quantity", min_value=0, step=1)
    expiry = st.number_input("Expiry Year", min_value=2023, step=1)
    if st.button("Add Product"):
        user.product_details(product_id, product_name, price, quantity, expiry)

elif choice == "Update Product":
    st.subheader("Update Product")
    product_id = st.number_input("Product ID", min_value=1, step=1)
    price = st.number_input("Updated Price", min_value=0, step=1)
    quantity = st.number_input("Updated Quantity", min_value=0, step=1)
    expiry = st.number_input("Updated Expiry Year", min_value=2023, step=1)
    if st.button("Update Product"):
        user.update_product(product_id, price, quantity, expiry)

elif choice == "View Product":
    st.subheader("View Product Details")
    product_id = st.number_input("Product ID", min_value=1, step=1)
    if st.button("View Product"):
        user.view_details(product_id)

elif choice == "Delete Product":
    st.subheader("Delete Product")
    product_id = st.number_input("Product ID", min_value=1, step=1)
    if st.button("Delete Product"):
        user.delete_product(product_id)

elif choice == "Calculate Total Amount":
    st.subheader("Calculate Total Amount")
    product_id = st.number_input("Product ID", min_value=1, step=1)
    if st.button("Calculate"):
        user.total_amount(product_id)
