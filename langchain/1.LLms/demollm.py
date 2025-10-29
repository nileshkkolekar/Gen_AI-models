from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  

LLM = OpenAI(model="GPT-3.5-turbo")

Result = LLM.invoke("what is capital of india")
