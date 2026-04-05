from openai import OpenAI
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()

# Get the API key from environment
api_key = os.getenv("OPENAI_API_KEY")

# Initialize client with the key
client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-4.1-mini",  # use a valid model name
    input="Write the summary of Ramayana"
)

print(response.output_text)
print(response.usage)



def main():
    print("Hello from langchain!")




if __name__ == "__main__":
    main()
