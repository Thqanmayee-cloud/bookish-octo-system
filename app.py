import streamlit as st

st.set_page_config(page_title="MiniStore", page_icon="🛍️", layout="wide")

# -----------------------------
# PRODUCTS
# -----------------------------
products = [
    {"name": "Wireless Headphones", "price": 79.99, "desc": "Noise cancelling audio", "cat": "Electronics"},
    {"name": "Smart Watch", "price": 129.99, "desc": "Fitness tracking device", "cat": "Electronics"},
    {"name": "Cotton T-Shirt", "price": 19.99, "desc": "Soft comfortable wear", "cat": "Fashion"},
    {"name": "Leather Backpack", "price": 89.99, "desc": "Stylish travel bag", "cat": "Fashion"},
    {"name": "Coffee Maker", "price": 59.99, "desc": "Fresh coffee at home", "cat": "Home"},
    {"name": "LED Desk Lamp", "price": 34.99, "desc": "Adjustable brightness", "cat": "Home"},
]

# -----------------------------
# SESSION STATE
# -----------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

if "page" not in st.session_state:
    st.session_state.page = "home"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -----------------------------
# SIMPLE NAVIGATION
# -----------------------------
st.sidebar.title("🛍️ MiniStore Menu")

page = st.sidebar.radio("Go to", ["Home", "Support Chatbot"])
st.session_state.page = page

st.sidebar.markdown("---")

# -----------------------------
# CART
# -----------------------------
st.sidebar.subheader("🛒 Cart")
st.sidebar.write("Items:", len(st.session_state.cart))
st.sidebar.write("Total:", round(sum(i["price"] for i in st.session_state.cart), 2))

if st.sidebar.button("Clear Cart"):
    st.session_state.cart = []
    st.rerun()

# -----------------------------
# HOME PAGE
# -----------------------------
if st.session_state.page == "Home":

    st.title("🛍️ MiniStore")
    st.write("Simple E-Commerce Demo App")

    st.markdown("---")
    st.subheader("⭐ Featured Products")

    cols = st.columns(3)

    for i, p in enumerate(products):
        with cols[i % 3]:
            st.markdown(f"### {p['name']}")
            st.write(p["desc"])
            st.write("Category:", p["cat"])
            st.write(f"💰 ${p['price']}")

            if st.button("Add to Cart", key=f"cart_{i}"):
                st.session_state.cart.append(p)
                st.success("Added to cart!")
                st.rerun()

# -----------------------------
# CHATBOT PAGE
# -----------------------------
else:

    st.title("💬 Support Chatbot")
    st.write("Ask anything about products, delivery, refunds, returns, payments")

    product_names = [p["name"].lower() for p in products]

    def bot_reply(msg):
        msg = msg.lower()

        for name in product_names:
            if name in msg:
                return "Yes 👍 that product is available in MiniStore."

        if "delivery" in msg or "shipping" in msg:
            return "Delivery takes 3–5 business days."

        if "refund" in msg:
            return "Refunds are processed in 5–7 days."

        if "return" in msg:
            return "Returns allowed within 7 days."

        if "payment" in msg:
            return "We accept UPI, cards, and COD."

        if "order" in msg:
            return "Please share your order ID."

        return "Ask about products, delivery, refunds, returns, payments."

    # chat history
    for chat in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(chat["user"])
        with st.chat_message("assistant"):
            st.write(chat["bot"])

    user = st.chat_input("Type your question...")

    if user:
        reply = bot_reply(user)

        st.session_state.chat_history.append({
            "user": user,
            "bot": reply
        })

        st.rerun()