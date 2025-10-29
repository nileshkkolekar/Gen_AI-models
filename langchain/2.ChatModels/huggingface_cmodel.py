from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of maharastra")

print(result.content)


# here we build chatmodel using opensource hugging face platform where thousand of model store for uses 
# after we learn how to download and use the opensource model