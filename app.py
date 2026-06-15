import streamlit as st

# ---------------------------
# PAGE CONFIGURATION
# ---------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS STYLING
# ---------------------------
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #f8fafc;
    }

    /* Hero Section */
    .hero {
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        padding: 40px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 3rem;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 1.2rem;
    }

    /* Section Titles */
    .section-title {
        font-size: 2rem;
        font-weight: bold;
        margin-top: 20px;
        margin-bottom: 15px;
        color: #1e293b;
    }

    /* Product Card */
    .product-card {
        background: white;
        padding: 20px;
        border-radius: 18px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
        transition: 0.3s;
        margin-bottom: 20px;
        min-height: 260px;
    }

    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0px 8px 18px rgba(0,0,0,0.15);
    }

    .product-name {
        font-size: 1.2rem;
        font-weight: bold;
        color: #111827;
        margin-bottom: 8px;
    }

    .product-price {
        font-size: 1.1rem;
        color: #16a34a;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .product-category {
        color: #64748b;
        font-size: 0.9rem;
        margin-bottom: 10px;
    }

    .footer {
        text-align: center;
        color: #64748b;
        margin-top: 40px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# SAMPLE PRODUCT DATABASE
# ---------------------------
products = [
    {
        "name": "Wireless Headphones",
        "price": 2999,
        "category": "Electronics",
        "description": "Premium Bluetooth headphones with noise cancellation."
    },
    {
        "name": "Smart Watch",
        "price": 4999,
        "category": "Electronics",
        "description": "Track fitness, heart rate, and notifications on the go."
    },
    {
        "name": "Running Shoes",
        "price": 3499,
        "category": "Fashion",
        "description": "Comfortable and lightweight shoes for daily workouts."
    },
    {
        "name": "Backpack Pro",
        "price": 1999,
        "category": "Accessories",
        "description": "Water-resistant backpack with laptop compartment."
    },
    {
        "name": "Coffee Maker",
        "price": 2499,
        "category": "Home",
        "description": "Brew delicious coffee at home in minutes."
    },
    {
        "name": "Desk Lamp",
        "price": 1299,
        "category": "Home",
        "description": "Modern LED lamp with adjustable brightness."
    }
]

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(
    list(set(product["category"] for product in products))
)

selected_category = st.sidebar.selectbox(
    "Browse Categories",
    categories
)

# Demo shopping cart
st.sidebar.markdown("---")
st.sidebar.subheader("🛒 Shopping Cart")

cart_items = 2
cart_total = 7998

st.sidebar.metric("Items", cart_items)
st.sidebar.metric("Total", f"₹{cart_total:,}")

st.sidebar.markdown("---")
st.sidebar.info(
    "This is a demo e-commerce website built using Streamlit."
)

# ---------------------------
# HERO SECTION
# ---------------------------
st.markdown("""
<div class="hero">
    <h1>🛒 MiniStore</h1>
    <p>Your One-Stop Shop for Everyday Essentials</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------
# WELCOME SECTION
# ---------------------------
st.markdown(
    '<div class="section-title">Welcome to MiniStore</div>',
    unsafe_allow_html=True
)

st.write("""
Discover high-quality products across electronics, fashion,
home essentials, and accessories. Enjoy a clean shopping
experience with carefully selected featured products.
""")

# ---------------------------
# FILTER PRODUCTS
# ---------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        p for p in products
        if p["category"] == selected_category
    ]

# ---------------------------
# FEATURED PRODUCTS SECTION
# ---------------------------
st.markdown(
    '<div class="section-title">⭐ Featured Products</div>',
    unsafe_allow_html=True
)

# Create responsive layout using columns
cols = st.columns(3)

for index, product in enumerate(filtered_products):
    with cols[index % 3]:

        st.markdown(f"""
        <div class="product-card">
            <div class="product-name">{product['name']}</div>
            <div class="product-price">₹{product['price']:,}</div>
            <div class="product-category">
                Category: {product['category']}
            </div>
            <div>
                {product['description']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            f"Add to Cart",
            key=f"cart_{index}"
        )

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("""
<div class="footer">
    © 2026 MiniStore • Demo E-Commerce Website Built with Streamlit
</div>
""", unsafe_allow_html=True)