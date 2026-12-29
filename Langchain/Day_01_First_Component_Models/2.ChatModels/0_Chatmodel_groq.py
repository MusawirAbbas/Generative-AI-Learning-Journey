
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

print("Calling Groq API...")

result = model.invoke("What is the capital of Pakistan?")

print("Response:")
print(result.content)