from emotion_chain import detect_emotion
from testimonial_chain import generate_testimonial_text

def generate_testimonial(brand, product, review, image_name=None):
    emotion = detect_emotion(review)

    testimonial = generate_testimonial_text(
        brand=brand,
        product=product,
        review=review,
        emotion=emotion
    )

    return {
        "brand": brand,
        "product": product,
        "emotion": emotion,
        "image": image_name,
        "testimonial": testimonial.strip()
    }
