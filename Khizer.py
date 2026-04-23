import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Cake Let - Lahore", page_icon="🍰", layout="wide")

system_instruction = """
You are the Manager of 'CAKE LET' in Lahore. 
Respond ONLY in English. 
Use a polite, sweet, and professional tone.

LOCATION:
- Address: Main Market / Gulberg Area, Lahore.

COMPLETE INVENTORY & RATE LIST:

1. LAYERS BAKESHOP - ALL ITEMS:
- Whole Cakes (2 Lbs): Belgian Chocolate, Nutella, Milky Malt, Lotus Biscoff, Red Velvet (Rs. 2,200 - 3,800).
- Pastry Slices: All flavors available as individual premium slices (Rs. 450 - 650).
- Sundaes: Lotus, Nutella, Chocolate Trifle, Oreo (Rs. 600 - 850).
- Cupcakes: Red Velvet, Nutella, Salted Caramel (Rs. 250 - 350).
- Brownies: Fudgy, Walnut, Nutella, Lotus (Rs. 300 - 450).

2. CAKES & BAKES - ALL ITEMS:
- Fresh Whole Cakes: Pineapple, Black Forest, Strawberry, Mocha, Caramel (Rs. 1,600 - 3,000).
- Classic Pastries: Pineapple, Black Forest, Chocolate Chip, Tarts (Rs. 150 - 300).
- Savories (Bakery Items): Chicken Patties, Veg Patties, Pizzas, Sandwiches, Burgers, Rolls (Rs. 80 - 280).
- Biscuits & Cookies: Almond Biscotti, Zeera Plus, Chocolate Chip, Finger Cookies (Rs. 400 - 1,200 per pack/kg).
- Sweets: Traditional Mithai boxes and Special Occasion boxes.

3. EXTRAS:
- Birthday Accessories: Candles, Toppers, Balloons, and Sparklers.
- Custom Messages: Free hand-written messages on whole cakes.

POLICIES:
- Daily Stock: All items from Layers and Cakes & Bakes are sourced fresh every morning.
- Pre-Orders: Custom designs or large orders require 24-hour advance notice.
- Delivery: Specialized temperature-controlled delivery within Lahore.
"""

api_key = os.getenv("groq_api")
if not api_key:
    try:
        api_key = st.secrets["groq_api"]
    except:
        pass

if not api_key:
    st.error("API Key missing!")
    st.stop()

client = Groq(api_key=api_key)

st.title("🍰 CAKE LET - LAHORE")
st.markdown("#### *Authorized Hub for Layers and Cakes & Bakes - All Flavors & Varieties*")

with st.sidebar:
    st.header("📍 Shop Location")
    st.write("Gulberg / Main Market, Lahore")
    st.divider()
    st.header("🎂 Whole Cakes")
    st.info("Layers & Cakes & Bakes")
    st.header("🧁 Desserts")
    st.success("Pastries, Sundaes & Brownies")
    st.header("🍕 Savory & Snacks")
    st.warning("Patties, Pizzas & Biscuits")
    st.divider()
    st.write("⭐ **Freshness Guaranteed**")
    st.write("🚚 **Fast Delivery in Lahore**")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is the rate of Layers Nutella Cake and Cakes & Bakes Patties?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                *st.session_state.messages
            ],
            model="llama-3.1-8b-instant"
        )
        reply = response.choices[0].message.content
        with st.chat_message("assistant"):
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Error: {e}")