import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_file_metadata(file_text):
    prompt = f"""
    Analyze this file content and classify its type (resume, invoice, certificate, other). 
    Provide a short summary (1-2 lines) and confidence score.
    Text: {file_text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user", "content": prompt}],
        max_tokens=200
    )

    # simple parse
    content = response.choices[0].message.content
    return content
