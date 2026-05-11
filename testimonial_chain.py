from langchain_core.prompts import PromptTemplate
from llm_loader import load_llm

llm = load_llm()

testimonial_prompt = PromptTemplate(
    input_variables=["brand", "product", "review", "emotion"],
    template="""
You are a professional marketing copywriter.

Brand: {brand}
Product: {product}
Emotion: {emotion}

Customer Review:
{review}

Write a compelling testimonial (30–50 words).
Do NOT mention AI or analysis.
"""
)

def generate_testimonial_text(brand, product, review, emotion):
    return llm.invoke(
        testimonial_prompt.format(
            brand=brand,
            product=product,
            review=review,
            emotion=emotion
        )
    )
