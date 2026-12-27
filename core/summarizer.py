
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    max_tokens=1000,
    temperature=0.5
)


def summarizer(email: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    You are an AI Email Conversation Analyzer.

    Analyze the following email conversation and provide:

    1. Conversation Summary
    2. Action Items (who needs to do what)
    3. Important Deadlines
    4. Suggested Reply

    Email Conversation:
    {email}
    """)

    chain = prompt | llm

    response = chain.invoke({"email": email})

    return response.content
