from transformers import pipeline

generator = pipeline("text-generation", model="distilgpt2")

def generate_text(prompt: str):
    output = generator(prompt, max_length=50, num_return_sequences=1)
    return output[0]["generated_text"]

def generate_text(prompt: str):
    output = generator(
        prompt,
        max_length=50,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        eos_token_id=generator.tokenizer.eos_token_id
    )
    return output[0]["generated_text"].strip()
