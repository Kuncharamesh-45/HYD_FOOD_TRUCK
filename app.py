import os
import pandas as pd
import streamlit as st
import google.genai as genai

st.set_page_config(page_title="Hyd Food Truck Check", page_icon="🚚")
st.title("🚚 Hyderabad Food Truck Order Checker")

df = pd.DataFrame([
    {"truck": "Kebab-e-Roll", "area": "Madhapur", "dish": "Shawarma", "price": 150, "rating": 4.6},
    {"truck": "Dosa Express", "area": "Gachibowli", "dish": "Dosa", "price": 110, "rating": 4.7},
    {"truck": "Biryani Box", "area": "Kukatpally", "dish": "Biryani", "price": 220, "rating": 4.5},
    {"truck": "Chai Cart", "area": "Secunderabad", "dish": "Irani Chai", "price": 70, "rating": 4.7},
    {"truck": "chicken 65", "area":"Kphb", "dish": "chicken 65", "price": 120,"rating": 4.6},
    {"truck": "Lassi point", "area":"SR nagar", "dish": "Sweet lassi", "price": 60,"rating": 4.4}
])

if "orders" not in st.session_state:
    st.session_state.orders = []
# Read secret safely (never crashes if secrets.toml is missing locally)
secret_key = ""
try:
    secret_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    secret_key = os.getenv("GEMINI_API_KEY", "")

api_key = st.sidebar.text_input("Gemini API Key", type="password", value=secret_key)

item = st.text_input("Food item", "Dosa")
qty = st.number_input("Qty", min_value=1, max_value=10, value=1)
budget = st.number_input("Budget (₹)", min_value=50, max_value=2000, value=200)

if st.button("Check Order", type="primary"):
    found = df[df["dish"].str.contains(item.strip(), case=False, na=False)]

    if found.empty:
        st.warning("Item not in menu. Asking AI for the closest option...")
        matched_truck = "AI Substitute"
        total = 0
        within_budget = False
    else:
        matched_truck = found["truck"].iloc[0]
        unit_price = int(found["price"].iloc[0])
        total = unit_price * qty
        within_budget = total <= budget
        status = "Within budget" if within_budget else "Over budget"
        st.success(f"Found: {matched_truck} | Total: ₹{total} | {status}")

    if api_key:
        try:
            client = genai.Client(api_key=api_key)
            prompt = (
                f"Order: {qty}x {item}, budget ₹{budget}.\n"
                f"Menu:\n{df.to_csv(index=False)}\n"
                "Reply in 2 short lines with availability, total/budget check, or closest swap."
            )
            res = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
            st.write(res.text)
        except Exception as err:
            st.error(f"Gemini request failed: {err}")
    else:
        st.info("Add GEMINI_API_KEY in Streamlit Secrets or the sidebar for AI advice.")

    if st.session_state is not None and not found.empty:
        st.session_state.orders.append({
            "truck": matched_truck,
            "dish": item.strip(),
            "qty": qty,
            "total_inr": total,
            "within_budget": within_budget,
        })

st.subheader("Menu")
st.dataframe(df, hide_index=True, use_container_width=True)

if st.session_state.orders:
    st.subheader("Session Orders")
    st.dataframe(pd.DataFrame(st.session_state.orders), hide_index=True, use_container_width=True)
