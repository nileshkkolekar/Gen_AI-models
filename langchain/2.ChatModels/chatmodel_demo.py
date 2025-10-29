from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()


model = ChatOpenAI(model='gpt-4',temperature=0.3)
#temperature he deside karte tumhala kas output pahije jr tumhi input 0 dile tr te determinstic and predictable answer denar
# if you give a 3 they give creative and random answer


result = model.invoke("what is capital india")

print(result)