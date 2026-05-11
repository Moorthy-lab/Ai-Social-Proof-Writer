import streamlit as st
import requests

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="AI Testimonial Generator",
    page_icon="⭐",
    layout="centered"
)

st.title("⭐ AI Testimonial Generator")
st.write("Upload a product image, add brand, product & review to generate a testimonial.")

# -------------------------
# Inputs (MATCH API FIELDS)
# -------------------------
brand = st.text_input("🏷️ Brand Name")
product = st.text_input("📦 Product Name")

review = st.text_area(
    "📝 Customer Review",
    placeholder="Example: This product is amazing and helped me a lot..."
)

image = st.file_uploader(
    "🖼️ Upload Product Image",
    type=["png", "jpg", "jpeg"]
)

if image:
    st.image(image, width=400)

# -------------------------
# Generate Button
# -------------------------
if st.button("✨ Generate Testimonial"):
    if not brand or not product or not review:
        st.warning("Please fill Brand, Product and Review.")
    else:
        with st.spinner("Generating testimonial..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/generate",
                    data={
                        "brand": brand,
                        "product": product,
                        "review": review
                    },
                    files={
                        "image": image
                    } if image else None,
                    timeout=120
                )

                if response.status_code == 200:
                    result = response.json()
                    st.success("Testimonial Generated 🎉")
                    st.markdown("### 🧾 Testimonial")
                    st.write(result["testimonial"])
                else:
                    st.error(f"API Error: {response.text}")

            except Exception as e:
                st.error(f"Connection Error: {e}")
