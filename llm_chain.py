import os
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langsmith import traceable
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
load_dotenv()

# LangSmith tracing decorator
@traceable
def get_llm_chain():
    llm = ChatOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        model="mistralai/mistral-7b-instruct:free"
    )
    prompt = ChatPromptTemplate.from_template("You are a helpful AI assistant. Answer the user's question: {question}")
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain
