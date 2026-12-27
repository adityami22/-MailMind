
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


def suggest_reply(summary: str, feedback: str = "") -> str:

    reply_prompt = ChatPromptTemplate.from_messages([
        ("system", """
        You are an AI Email Reply Suggestor.

        Generate a professional, polite and relevant
        reply based on the given email summary.

        Follow the user's additional instructions
        if provided.

        Return only the suggested reply.
        """),

        ("human", """
        Email Summary:
        {email}

        Additional Instructions:
        {feedback}
        """)
    ])

    chain = reply_prompt | llm | StrOutputParser()

    reply = chain.invoke({
        "email": summary,
        "feedback": feedback
    })

    return reply


def regenerate(summary: str, feedback: str) -> str:

    regenerate_reply = suggest_reply(summary, feedback)

    return regenerate_reply
