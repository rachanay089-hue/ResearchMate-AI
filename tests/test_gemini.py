
from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("ERROR: API key not found.")
else:
    print("API key detected successfully.")

    try:
        print("Connecting to Gemini...")

        llm = ChatGoogleGenerativeAI(
            model="gemini-3.8-flash",
            temperature=0,
            timeout=20,
            max_retries=0
        )

        response = llm.invoke(
            "Reply with exactly: GEMINI CONNECTION SUCCESS"
        )

        print("\nGemini response:")
        print(response.content)

    except Exception as error:
        print("\nGemini connection failed:")
        print(type(error).__name__)
        print(str(error)[:1500])
