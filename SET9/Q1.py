# SET-9 | Q1: Generative AI – Question and Response

# Install first: pip install openai
# Set API key in Windows PowerShell:
# $env:OPENAI_API_KEY="your_api_key"
from openai import OpenAI
client = OpenAI()

question = input("Enter your question: ")
response = client.responses.create(
    model="gpt-4.1-mini",
    input=question
)
print("AI Response:")
print(response.output_text)
