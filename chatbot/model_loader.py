from transformers import pipeline

def load_model(model_name="google/flan-t5-small"):
    """
    Load an instruction-tuned model for Q&A/chat.
    """
    generator = pipeline("text2text-generation", model=model_name)
    return generator
