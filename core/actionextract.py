
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    max_tokens=500,
    temperature=0.5
)


def actionextract(summary: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    You are an AI assistant.

    Extract all action items from the following email summary.

    Identify:
    1. Person responsible
    2. Task assigned

    Summary:
    {summary}
    """)

    chain = prompt | llm | StrOutputParser()

    action = chain.invoke({"summary": summary})

    return action
