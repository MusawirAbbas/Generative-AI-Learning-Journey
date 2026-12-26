# print("Step 1: Python program started!")

# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv

# print("Step 2: Import successful!")

# load_dotenv()

# print("Step 3: Environment variables loaded!")

# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0
# )

# print("Step 4: OpenAI model initialized!")

# result = llm.invoke("What is the capital of Pakistan?")

# print("Step 5: Response received!")
# print(result.content)


print("Step 1: Python program started!")

from langchain_groq import ChatGroq
from dotenv import load_dotenv

print("Step 2: Import successful!")

load_dotenv()

print("Step 3: Environment variables loaded!")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

print("Step 4: Groq model initialized!")

result = llm.invoke("What is the capital of Pakistan?")

print("Step 5: Response received!")
print(result.content)