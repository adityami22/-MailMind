
from core.summarizer import summarizer
from core.actionextract import actionextract
from core.deadlineextractor import deadline
from core.suggestreply import suggest_reply, regenerate

from core.vector import build_vector_store, get_retriever


email = """
Hi Rahul,

I suggest extending the deadline by 5 days. We still need to complete chatbot integration and test the response accuracy.

I believe January 15 would be a realistic deadline.

Regards,
Amit
"""


# Step 1: Generate summary
summary = summarizer(email)

print("\n===== EMAIL SUMMARY =====")
print(summary)


# Step 2: Extract action items
actions = actionextract(summary)

print("\n===== EXTRACTED ACTION ITEMS =====")
print(actions)


# Step 3: Extract deadlines
deadlines = deadline(email)

print("\n===== EXTRACTED DEADLINES =====")
print(deadlines)


# Step 4: Build Vector Store
vector_store = build_vector_store(
    email,
    conversation_id="email_001"
)

print("\nEmail stored in ChromaDB successfully!")


# Step 5: Create Retriever
retriever = get_retriever(
    vector_store,
    k=3,
    conversation_id="email_001"
)


# Step 6: Ask questions about the email
while True:

    question = input(
        "\nAsk something about this email (or type exit): "
    )

    if question.lower().strip() == "exit":
        break

    results = retriever.invoke(question)

    print("\n===== RETRIEVED EMAIL CONTENT =====")

    if not results:
        print("No relevant information found.")

    for doc in results:
        print(doc.page_content)


# Step 7: Generate suggested reply
reply = suggest_reply(summary)


# Step 8: Human-in-the-Loop
while True:

    print("\n===== SUGGESTED REPLY =====")
    print(reply)

    decision = input(
        "\nDo you like this reply? (yes/no): "
    ).strip().lower()

    if decision == "yes":

        print("\nReply accepted!")
        break

    elif decision == "no":

        feedback = input(
            "\nEnter the changes you want: "
        )

        reply = regenerate(summary, feedback)

    else:

        print("Please enter yes or no.")
