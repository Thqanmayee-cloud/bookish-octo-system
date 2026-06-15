import streamlit as st

# ---------------------------------------------------------
# Page Configuration & Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="MiniStore | Premium E-Commerce Demo",
    page_icon="🛍️",
    layout="wide",
)

# Custom CSS for product cards and a pseudo-floating support button link
st.markdown(
    """
    <style>
    .main { background-color: #f9fafb; }
    h1, h2, h3 { color: #1f2937 !important; font-family: 'Inter', sans-serif; }
    
    /* Product Card Styling */
    .product-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
        border: 1px solid #e5e7eb;
        height: 100%;
    }
    .product-title { font-size: 1.15rem; font-weight: 600; color: #111827; }
    .product-cat { font-size: 0.8rem; text-transform: uppercase; color: #9ca3af; margin-bottom: 8px; }
    .product-price { font-size: 1.3rem; font-weight: 700; color: #2563eb; margin: 10px 0; }
    .product-desc { font-size: 0.9rem; color: #4b5563; min-height: 55px; }
    
    /* Callout Support Section styled cleanly at the bottom */
    .support-footer-box {
        background-color: #eff6ff;
        border: 1px solid #bfdbfe;
        padding: 20px;
        border-radius: 12px;
        margin-top: 50px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Global State Management (Cart Shared Across Pages)
# ---------------------------------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = {}

def add_to_cart(product_name, price):
    if product_name in st.session_state.cart:
        st.session_state.cart[product_name]["quantity"] += 1
    else:
        st.session_state.cart[product_name] = {"price": price, "quantity": 1}

def clear_cart():
    st.session_state.cart = {}

# Shared Dataset
products = [
    {"id": 1, "name": "Minimalist Leather Watch", "category": "Apparel & Accessories", "price": 129.00, "desc": "Classic analog timepiece featuring a genuine Italian leather band."},
    {"id": 2, "name": "Noise-Cancelling Headphones", "category": "Electronics", "price": 249.99, "desc": "Hybrid active noise cancellation with 40-hour battery life."},
    {"id": 3, "name": "Ergonomic Ceramic Mug", "category": "Home & Living", "price": 35.00, "desc": "Hand-thrown stoneware mug designed to fit comfortably in your hands."},
    {"id": 4, "name": "Merino Wool Knit Sweater", "category": "Apparel & Accessories", "price": 89.50, "desc": "Ultra-soft premium responsibly sourced merino wool regular fit sweater."},
    {"id": 5, "name": "Mechanical Wireless Keyboard", "category": "Electronics", "price": 145.00, "desc": "Compact 75% layout with hot-swappable linear mechanical switches."},
    {"id": 6, "name": "Scented Soy Wax Candle Set", "category": "Home & Living", "price": 42.00, "desc": "Three premium hand-poured candles with sandalwood and cedar notes."},
]

# ---------------------------------------------------------
# Sidebar (Filters & Cart Summary)
# ---------------------------------------------------------
with st.sidebar:
    st.title("🛒 MiniStore Desk")
    st.subheader("Filter Inventory")
    categories = ["All Categories"] + list(set(p["category"] for p in products))
    selected_category = st.selectbox("Choose a category:", categories)
    st.markdown("---")
    
    st.markdown("### Your Cart Summary")
    if not st.session_state.cart:
        st.info("Your shopping cart is empty.")
    else:
        total_cost = 0.0
        for item_name, details in st.session_state.cart.items():
            item_total = details["price"] * details["quantity"]
            total_cost += item_total
            st.write(f"**{item_name}** (x{details['quantity']}) — ${item_total:,.2f}")
        st.markdown("---")
        st.markdown(f"### Total Cost: :blue[${total_cost:,.2f}]")
        if st.button("Proceed to Checkout", type="primary", use_container_width=True):
            st.toast("🚀 Checkout simulation successful!", icon="🎉")
        if st.button("Clear Cart", use_container_width=True):
            clear_cart()
            st.rerun()

# ---------------------------------------------------------
# Main Homepage Rendering
# ---------------------------------------------------------
st.title("🛍️ MiniStore")
st.subheader("Curated Essentials for the Modern Lifestyle")
st.markdown("Welcome to **MiniStore**. Navigate using the sidebar to check out our support options!")
st.markdown("---")

filtered_products = products if selected_category == "All Categories" else [p for p in products if p["category"] == selected_category]

st.write(f"### Featured Products ({len(filtered_products)})")
columns_per_row = 3

for i in range(0, len(filtered_products), columns_per_row):
    row_products = filtered_products[i : i + columns_per_row]
    cols = st.columns(columns_per_row)
    for index, product in enumerate(row_products):
        with cols[index]:
            st.markdown(
                f"""
                <div class="product-card">
                    <div class="product-cat">{product['category']}</div>
                    <div class="product-title">{product['name']}</div>
                    <div class="product-desc">{product['desc']}</div>
                    <div class="product-price">${product['price']:.2f}</div>
                </div>
                """, unsafe_allow_html=True
            )
            st.button("Add to Cart", key=f"prod_{product['id']}", use_container_width=True, on_click=add_to_cart, args=(product["name"], product["price"]))

# Floating-Style Support Navigation Alert Banner at bottom
st.markdown(
    """
    <div class="support-footer-box">
        <div>
            <h4 style="margin:0; padding:0; color:#1e40af;">Need Assistance with an Order?</h4>
            <p style="margin:5px 0 0 0; font-size:0.9rem; color:#1e3a8a;">Our intelligent rule-based MiniBot is available 24/7 to solve delivery, refund, and product issues instantly.</p>
        </div>
    </div>
    """, unsafe_allow_html=True
)

# Streamlit native link page switcher button targeting the file in the /pages directory
st.page_link("pages/support_chatbot.py", label="💬 Launch Support Chatbot Window", icon="🤖")