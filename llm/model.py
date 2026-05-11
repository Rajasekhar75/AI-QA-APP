from utils.prompt import build_prompt
from utils.logger import logger
import os
from dotenv import load_dotenv
from groq import Groq

## Load environment variables
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

client = Groq()

def get_answer(query):
    # Build structured prompt for LLM
    messages = build_prompt(query)
    
    try:
        logger.info(f"User Query: {query}")

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages
        )

        answer = response.choices[0].message.content

        logger.info(f"Response Generated Successfully")

        return answer
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return "Something went wrong. Please try again."