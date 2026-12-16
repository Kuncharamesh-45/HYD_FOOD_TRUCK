import streamlit as st
import requests
import json

st.set_page_config(page_title="HYD Food Truck", page_icon="🚚")
st.title("🚚 HYD Food Truck Finder")
st.write("Find best food trucks in Hyderabad + AI recommendations")

# Get API key from Secrets
API_KEY = st.secrets.get("GEMINI_API_KEY", "")

search = st.text_input("What do you want to eat?", placeholder="eg: Biryani, Shawarma, Momos...")

trucks = [
    {"name": "Biryani Truck - Banjara Hills", "food": "Biryani, Haleem", "price": "₹150-250"},
    {"name": "Shawarma Point - Jubilee Hills", "food": "Shawarma, Grill", "price": "₹100-200"},
    {"name": "Momos Hub - KPHB", "food": "Momos, Noodles", "price": "₹80-150"},
    {"name": "Chaat Cart - Madhapur", "food": "Chaat, Pani Puri", "price": "₹50-120"},
    {"name": "Burger Wheels - Gachibowli", "food": "Burger, Fries", "price": "₹120-220"},
]

if st.button("Search"):
    if not search:
        st.warning("Type something to search")
    else:
        st.subheader(f"Results for '{search}'")
        for t in trucks:
            if search.lower() in t["food"].lower() or search.lower() in t["name"].lower():
                st.write(f"**{t['name']}** - {t['food']} - {t['price']}")
        
        st.subheader("🤖 AI Recommendation")
        if not API_KEY:
            st.error("API Key not found in Secrets")
        else:
            with st.spinner("AI is thinking..."):
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"
                payload = {"contents": [{"parts": [{"text": f"Suggest best food trucks in Hyderabad for {search}. Give 3 short suggestions."}]}]}
                try:
                    r = requests.post(url, json=payload, timeout=30)
                    data = r.json()
                    text = data["candidates"][0]["content"]["parts"][0]["text"]
                    st.write(text)
                except Exception as e:
                    st.error(f"AI Error: {e}")
                    st.write("Try: Biryani Truck in Banjara Hills is most popular.")
