import streamlit as st
from openai import OpenAI

# ------------------------------------
# PAGE CONFIG
# ------------------------------------
st.set_page_config(
    page_title="MiniStore Support",
    page_icon="💬",
    layout="wide"
)

# ------------------------------------
# OPENAI CLIENT
# ------------------------------------
client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)

# ------------------------------------
# PRODUCT CATALOG
# ------------------------------------
PRODUCT_CATALOG = """
MiniStore Product Catalog

1. Wireless Headphones
   Price: ₹2999
   Category: Electronics
   Description: Premium Bluetooth headphones with noise cancellation.

2. Smart Watch
   Price: ₹4999
   Category: Electronics
   Description: Track fitness, heart rate, and notifications on the go.

3. Running Shoes
   Price: ₹3499
   Category: Fashion
   Description: Comfortable and lightweight shoes for daily workouts.

4. Backpack Pro
   Price: ₹1999
   Category: Accessories
   Description: Water-resistant backpack with laptop compartment.

5. Coffee Maker
   Price: ₹2499
   Category: Home
   Description: Brew delicious coffee at home in minutes.

6. Desk Lamp
   Price: ₹1299
   Category: Home
   Description: Modern LED lamp with adjustable brightness.
"""

# ------------------------------------
# SYSTEM PROMPT
# ------------------------------------
SYSTEM_PROMPT = f"""
You are MiniStore's professional customer support representative.

Your responsibilities include helping customers with:

- Products
- Product information
- Pricing
- Orders
- Delivery
- Shipping
- Returns
- Refunds
- Payment methods
- Store policies

Product Catalog:
{PRODUCT_CATALOG}

Rules:

1. Only answer questions related to MiniStore.
2. Use the product catalog when answering product questions.
3. Be professional, polite, concise, and helpful.
4. Never answer unrelated questions.
5. If the user asks unrelated questions such as:
   - General knowledge
   - Coding
   - Politics
   - Mathematics
   - Entertainment
   - Personal advice

   Respond with:

   "I'm MiniStore's customer support assistant. I can help with products, orders, delivery, refunds, returns, payments, and other store-related questions."

6. Never claim actions were performed.
7. Do not invent order information.
8. If order details are unavailable, ask the user for their order ID.
"""

# ------------------------------------
# SESSION STATE
# ------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content":
            "Hello! Welcome to MiniStore Support. How can I help you today?"
        }
    ]

# ------------------------------------
# TITLE
# ------------------------------------
st.title("💬 MiniStore Support Chatbot")

st.caption(
    "Ask questions about products, orders, shipping, returns, refunds, and payments."
)

# ------------------------------------
# DISPLAY CHAT HISTORY
# ------------------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------------------
# CHAT INPUT
# ------------------------------------
user_prompt = st.chat_input(
    "Ask a MiniStore support question..."
)

if user_prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Build conversation
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    for msg in st.session_state.messages:
        messages.append(
            {
                "role": msg["role"],
                "content": msg["content"]
            }
        )

    try:

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            temperature=0.3
        )

        assistant_reply = (
            response.choices[0]
            .message
            .content
        )

    except Exception as e:

        assistant_reply = (
            f"⚠️ Support service temporarily unavailable.\n\n{str(e)}"
        )

    # Store assistant reply
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    with st.chat_message("assistant"):
        st.markdown(assistant_reply)