import os, sys
from google import genai
from dotenv import load_dotenv


def main():
    load_dotenv()
#    api_key = os.getenv("GEMINI_API_KEY")
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=promt
    )
    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    print(response.text)
    

if len(sys.argv) > 1:
    # Получаем первую строку из аргументов
    promt = sys.argv[1]
    print(f"Вы передали строку: {promt}")
else:
    print("Please enter promt as argument")
    sys.exit(1)

if __name__ == "__main__":
    main()
