from transformers import pipeline

chat_model = pipeline("text-generation", model="gpt2")

def ask_ai(text):
    result = chat_model(text, max_length=100)
    return result[0]["generated_text"]