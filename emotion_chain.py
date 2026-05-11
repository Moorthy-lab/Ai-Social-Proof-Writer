from langchain_core.prompts import PromptTemplate
from llm_loader import load_llm

llm = load_llm()

emotion_prompt = PromptTemplate(
    input_variables=["review"],
    template="""
Analyze the customer review and return ONLY ONE emotion
from this list:
Joy, Trust, Excitement, Frustration, Confusion, Disappointment, Surprise, Neutral

Review:
{review}

Emotion:
"""
)

def detect_emotion(review: str) -> str:
    response = llm.invoke(emotion_prompt.format(review=review))
    return response.strip()
