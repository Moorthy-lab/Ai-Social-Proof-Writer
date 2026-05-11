import os
from langchain_community.llms import LlamaCpp

def load_llm():
    # Construct path to the local GGUF model file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(
        current_dir,
        "qwen_finetuned",
        "qwen-finetuned-q4_k_m.gguf"
    )
    
    return LlamaCpp(
        model_path=model_path,
        temperature=0.7,
        n_ctx=2048,
        n_batch=512,
        verbose=False
    )
