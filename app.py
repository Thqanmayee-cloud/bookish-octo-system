import streamlit as pd
import streamlit as st

# ---------------------------------------------------------
# Page Configuration & Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="MiniStore | Premium E-Commerce Demo",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS to inject modern, clean styling and card hovering effects
st.markdown(
    """
    <style>
    /* Global Background and Typography */
    .main {
        background-color: #f9fafb;
    }
    h1, h2, h3 {
        color: #1f2937 !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Product Card Styling */
    .product-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 20px;
        border: 1px solid #e5e7eb;
        height: 100%;
    }
    .product-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    }
    
    /* Product Info Formatting */
    .product-title {
        font-size: 1.15rem;
        font-weight: 600;
        color: #111827;
        margin-bottom: 4px;
    }
    .product-cat {
        font-size: 0.8rem;
        text-transform: uppercase;
        color: #9ca3af;
        letter-spacing: 0.05em;
        margin-bottom: 8px;
    }
    .product-price {
        font-size: 1.3rem;
        font-weight: 700;
        color: #2563eb;
        margin: 10px 0;
    }
    .product-desc {
        font-size: 0.9rem;
        color: #4b5563;
        min-height: 55px;
    }
    
    /* Sidebar Cart Styling */
    .cart-header {
        font-size: 1.2rem;
        font-weight: 600;
        color: #374151;
        border-bottom: 2px solid #e5e7eb;
        padding-bottom: 8px;
        margin-bottom: 12px;
    }
    .cart-item {
        display: flex;
        justify-content: space-between;
        font-size: 0.9rem;
        color: #4b5563;
        margin-bottom: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# State Management (Shopping Cart)
# ---------------------------------------------------------
# Initialize session state for cart if it doesn't exist
if "cart" not in st.session_state:
    st.session_state.cart = {}


def add_to_cart(product_name, price):
    """Adds a product item to the session state cart dictionary."""
    if product_name in st.session_state.cart:
        st.session_state.cart[product_name]["quantity"] += 1
    else:
        st.session_state.cart[product_name] = {"price": price, "quantity": 1}


def clear_cart():
    """Resets the shopping cart."""
    st.session_state.cart = {}


# ---------------------------------------------------------
# Sample Product Dataset
# ---------------------------------------------------------
products = [
    {
        "id": 1,
        "name": "Minimalist Leather Watch",
        "category": "Apparel & Accessories",
        "price": 129.00,
        "desc": "Classic analog timepiece featuring a genuine Italian leather band and sapphire crystal glass.",
    },
    {
        "id": 2,
        "name": "Noise-Cancelling Headphones",
        "category": "Electronics",
        "price": 249.99,
        "desc": "Hybrid active noise cancellation with 40-hour battery life and high-fidelity spatial audio.",
    },
    {
        "id": 3,
        "name": "Ergonomic Ceramic Mug",
        "category": "Home & Living",
        "price": 35.00,
        "desc": "Hand-thrown stoneware mug designed to fit comfortably in your hands. Dishwasher safe.",
    },
    {
        "id": 4,
        "name": "Merino Wool Knit Sweater",
        "category": "Apparel & Accessories",
        "price": 89.50,
        "desc": "Ultra-soft premium responsibly sourced merino wool tailored for a clean, regular fit.",
    },
    {
        "id": 5,
        "name": "Mechanical Wireless Keyboard",
        "category": "Electronics",
        "price": 145.00,
        "desc": "Compact 75% layout with hot-swappable linear switches and seamless aluminum housing.",
    },
    {
        "id": 6,
        "name": "Scented Soy Wax Candle Set",
        "category": "Home & Living",
        "price": 42.00,
        "desc": "Three premium hand-poured candles with notes of sandalwood, amber, and fresh cedarwood.",
    },
]

# ---------------------------------------------------------
# Sidebar Section (Filters & Shopping Cart)
# ---------------------------------------------------------
with st.sidebar:
    st.title("🛒 MiniStore Desk")

    # Category Filtering Interaction
    st.subheader("Filter Inventory")
    categories = ["All Categories"] + list(
        set(p["category"] for p in products)
    )
    selected_category = st.selectbox("Choose a category:", categories)

    st.markdown("---")

    # Shopping Cart Display
    st.markdown('<div class="cart-header">Your Cart Summary</div>', unsafe_allow_html=True)

    if not st.session_state.cart:
        st.info("Your shopping cart is currently empty.")
    else:
        total_cost = 0.0
        for item_name, details in st.session_state.cart.items():
            item_total = details["price"] * details["quantity"]
            total_cost += item_total
            st.markdown(
                f'<div class="cart-item"><span>{item_name} (x{details["quantity"]})</span> <b>${item_total:,.2f}</b></div>',
                unsafe_allow_html=True,
            )

        st.markdown("---")
        st.markdown(
            f"### **Total Cost:** <span style='color:#2563eb;'>${total_cost:,.2f}</span>",
            unsafe_allow_html=True,
        )

        # Checkout actions simulated
        if st.button("Proceed to Checkout", type="primary", use_container_width=True):
            st.toast("🚀 This demo checkout simulation was successful!", icon="🎉")
        if st.button("Clear Cart", use_container_width=True):
            clear_cart()
            st.rerun()

# ---------------------------------------------------------
# Main Homepage Section
# ---------------------------------------------------------
# App Header Banner
st.title("🛍️ MiniStore")
st.subheader("Curated Essentials for the Modern Lifestyle")
st.markdown(
    "Welcome to **MiniStore**. Explore our carefully selected collection of premium goods engineered for utility, minimalist elegance, and enduring style."
)
st.markdown("---")

# Filtered product logic based on Sidebar choice
filtered_products = (
    products
    if selected_category == "All Categories"
    else [p for p in products if p["category"] == selected_category]
)

st.write(f"### Featured Products ({len(filtered_products)})")

# Dynamic Responsive Grid System using columns (3 items per row grid)
columns_per_row = 3

for i in range(0, len(filtered_products), columns_per_row):
    # Slice the items array for the current row
    row_products = filtered_products[i : i + columns_per_row]
    cols = st.columns(columns_per_row)

    # Render each item card inside its designated layout column
    for index, product in enumerate(row_products):
        with cols[index]:
            # HTML/CSS wrapper content for UI card
            st.markdown(
                f"""
                <div class="product-card">
                    <div class="product-cat">{product['category']}</div>
                    <div class="product-title">{product['name']}</div>
                    <div class="product-desc">{product['desc']}</div>
                    <div class="product-price">${product['price']:.2f}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            # Functional Streamlit button tied into state logic for purchases
            # Using unique keys based on ID to avoid rendering namespace overlap collisions
            st.button(
                "Add to Cart",
                key=f"prod_{product['id']}",
                type="secondary",
                use_container_width=True,
                on_click=add_to_cart,
                args=(product["name"], product["price"]),
            )
    # Extra spacing cushion between rendering loop passes
    st.write("")