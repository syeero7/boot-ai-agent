import os
import sys
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()


def main():
    args = sys.argv
    if len(args) <= 1:
        print("Prompt is missing")
        sys.exit(1)

    prompt = args[1]
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )

    if "--verbose" in args:
        print(f"User prompt: {args[1]}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(response.text)


if __name__ == "__main__":
    main()
