import streamlit as st

st.title("🚚 HYD Food Truck Finder")

search = st.text_input("What do you want to eat?", placeholder="eg: Biryani, Shawarma, Momos...")

trucks = [
    ("Biryani Truck - Banjara Hills", "Biryani, Haleem", "₹150-250"),
    ("Shawarma Point - Jubilee Hills", "Shawarma, Grill", "₹100-200"),
    ("Momos Hub - KPHB", "Momos, Noodles", "₹80-150"),
    ("Chaat Cart - Madhapur", "Chaat, Pani Puri", "₹50-120"),
    ("Burger Wheels - Gachibowli", "Burger, Fries", "₹120-220"),
]

if st.button("Search"):
    if not search:
        st.warning("Type something to search")
    else:
        st.subheader(f"Results for '{search}'")
        found = False
        for name, food, price in trucks:
            if search.lower() in food.lower() or search.lower() in name.lower():
                st.write(f"**{name}** - {food} - {price}")
                found = True
        if not found:
            st.write("No truck found. Try Biryani, Shawarma, Momos, Chaat, Burger")
