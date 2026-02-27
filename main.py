import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse


load_dotenv()



api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("Api key is not set!")

client = genai.Client(api_key=api_key)

prompt="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

parser = argparse.ArgumentParser(description="Chatbot")

parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(model='gemini-2.5-flash', contents=messages)

if response.usage_metadata is None:
    raise RuntimeError('No response received. Possible failed API request')

promptTokens = response.usage_metadata.prompt_token_count
responseTokens = response.usage_metadata.candidates_token_count

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {promptTokens}")
    print(f"Response tokens: {responseTokens}")
    print(f"Response: {response.text}")
else:
    print(f"Response: {response.text}")

def main():
    print("Hello from my-first-agent!")


if __name__ == "__main__":
    main()
