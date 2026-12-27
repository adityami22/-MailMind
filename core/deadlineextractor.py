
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


def deadline(email: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    You are an AI Email Deadline Extraction Assistant.

    Analyze the following email conversation and extract all
    important deadlines and dates.

    Your tasks:

    1. Identify all mentioned deadlines.
    2. Identify the task associated with each deadline.
    3. Identify the person responsible, if mentioned.
    4. Extract meeting dates or important event dates.
    5. If a date is ambiguous, mention that it is ambiguous.
    6. Do not invent or assume any deadlines.
    7. If no deadlines are mentioned, clearly state
       "No deadlines found."

    Email Conversation:
    {email}

    Provide the output in the following format:

    IMPORTANT DEADLINES:

    1. Deadline:
       Task:
       Responsible Person:

    MEETING DATES:

    1. Date:
       Purpose:
    """)

    chain = prompt | llm | StrOutputParser()

    deadline_result = chain.invoke({"email": email})

    return deadline_result
