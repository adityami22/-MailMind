
import streamlit as st

from core.summarizer import summarizer
from core.actionextract import actionextract
from core.deadlineextractor import deadline
from core.suggestreply import suggest_reply, regenerate
from core.vector import build_vector_store, get_retriever


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MailMind | AI Email Intelligence",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 0%, #202044 0%, transparent 30%),
        radial-gradient(circle at 90% 10%, #142d45 0%, transparent 25%),
        #0b1020;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #11182b, #0c1221);
    border-right: 1px solid #26334d;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.main-title {
    font-size: 39px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #ffffff;
    margin-bottom: 2px;
}

.gradient-text {
    background: linear-gradient(90deg, #a78bfa, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 28px;
}

.section-title {
    color: #f8fafc;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 12px;
}

.info-card {
    background: linear-gradient(145deg, #18233b, #111a2d);
    border: 1px solid #2c3b58;
    border-radius: 15px;
    padding: 20px;
    min-height: 115px;
}

.info-label {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.info-value {
    color: #ffffff;
    font-size: 24px;
    font-weight: 800;
    margin-top: 10px;
}

.content-card {
    background: #131d31;
    border: 1px solid #293954;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 15px;
}

.status-pill {
    display: inline-block;
    background: #123c36;
    color: #6ee7b7;
    padding: 6px 13px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

.stButton > button {
    border-radius: 10px;
    border: 1px solid #6d5ce7;
    background: linear-gradient(90deg, #7258e8, #477fe8);
    color: white;
    font-weight: 700;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border-color: #a78bfa;
    box-shadow: 0 0 18px #7258e855;
    color: white;
}

.stTextArea textarea {
    background: #101a2c !important;
    color: #f8fafc !important;
    border: 1px solid #334765 !important;
    border-radius: 12px !important;
}

.stTextInput input {
    background: #101a2c !important;
    color: white !important;
    border-radius: 10px !important;
}

div[data-testid="stMetric"] {
    background: #172239;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #293954;
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

.stTabs [data-baseweb="tab"] {
    color: #94a3b8;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #a78bfa !important;
}

hr {
    border-color: #293954;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "email": "",
    "summary": "",
    "actions": "",
    "deadlines": "",
    "vector_store": None,
    "retriever": None,
    "reply": "",
    "processed": False,
    "accepted": False,
    "last_question": "",
    "search_results": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <h1 style="font-size:27px; font-weight:800;">
        ✉️ <span style="color:#a78bfa;">Mail</span>Mind
    </h1>
    <p style="color:#94a3b8; font-size:12px;">
        AI EMAIL INTELLIGENCE PLATFORM
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🚀 Workspace")

    page = st.radio(
        "Navigate",
        [
            "Email Dashboard",
            "RAG Search",
            "AI Reply Assistant"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### ⚙️ System Status")

    if st.session_state.processed:
        st.success("Email processed")
    else:
        st.info("Waiting for email")

    if st.session_state.vector_store is not None:
        st.success("ChromaDB connected")
    else:
        st.warning("Vector store not initialized")

    st.divider()

    st.caption("POWERED BY")
    st.markdown("**LangChain · Groq · ChromaDB**")
    st.caption("MailMind © 2026")


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div>
    <div class="main-title">
        Your Email, <span class="gradient-text">Intelligently Managed.</span>
    </div>
    <div class="subtitle">
        Understand conversations. Extract decisions.
        Discover deadlines. Generate smarter replies.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# EMAIL DASHBOARD
# ==========================================

if page == "Email Dashboard":

    st.markdown("## 📩 Email Intelligence")

    st.markdown(
        "Paste your email conversation below to extract meaningful insights."
    )

    email_input = st.text_area(
        "Email Conversation",
        value=st.session_state.email or """Hi Rahul,

I suggest extending the deadline by 5 days.
We still need to complete chatbot integration
and test the response accuracy.

I believe January 15 would be a realistic deadline.

Regards,
Amit""",
        height=230,
        placeholder="Paste your email conversation here..."
    )

    if st.button(
        "✨ Analyze Email with AI",
        use_container_width=True
    ):

        if not email_input.strip():
            st.warning("Please enter an email first.")

        else:

            try:

                st.session_state.email = email_input
                st.session_state.processed = False
                st.session_state.accepted = False
                st.session_state.reply = ""
                st.session_state.vector_store = None
                st.session_state.retriever = None

                with st.spinner("🤖 AI is analyzing your email..."):

                    # Step 1: Summarization
                    summary = summarizer(email_input)

                    # Step 2: Action extraction
                    actions = actionextract(summary)

                    # Step 3: Deadline extraction
                    deadlines = deadline(email_input)

                    # Step 4: Build Vector Store
                    vector_store = build_vector_store(
                        email_input,
                        conversation_id="email_001"
                    )

                    # Step 5: Create Retriever
                    retriever = get_retriever(
                        vector_store,
                        k=3,
                        conversation_id="email_001"
                    )

                    # Step 6: Generate Suggested Reply
                    reply = suggest_reply(summary)

                    # Save results
                    st.session_state.summary = summary
                    st.session_state.actions = actions
                    st.session_state.deadlines = deadlines
                    st.session_state.vector_store = vector_store
                    st.session_state.retriever = retriever
                    st.session_state.reply = reply
                    st.session_state.processed = True

                st.success("Email successfully analyzed!")

            except Exception as e:

                st.error(f"Something went wrong: {str(e)}")


    # ======================================
    # DISPLAY ANALYSIS
    # ======================================

    if st.session_state.processed:

        st.divider()

        st.markdown("## 📊 Email Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("AI Summary", "Generated")

        with col2:
            st.metric("Action Items", "Extracted")

        with col3:
            st.metric("Deadlines", "Detected")

        st.divider()

        tab1, tab2, tab3 = st.tabs([
            "📝 Summary",
            "🎯 Action Items",
            "📅 Deadlines"
        ])

        with tab1:

            st.markdown("### Email Summary")

            st.markdown(
                f'<div class="content-card">{st.session_state.summary}</div>',
                unsafe_allow_html=True
            )

        with tab2:

            st.markdown("### Extracted Action Items")

            st.markdown(
                f'<div class="content-card">{st.session_state.actions}</div>',
                unsafe_allow_html=True
            )

        with tab3:

            st.markdown("### Important Deadlines")

            st.markdown(
                f'<div class="content-card">{st.session_state.deadlines}</div>',
                unsafe_allow_html=True
            )


# ==========================================
# RAG SEARCH
# ==========================================

elif page == "RAG Search":

    st.markdown("## 🔍 Smart Email Search")

    st.markdown(
        "Ask questions about your stored email conversation."
    )

    if st.session_state.retriever is None:

        st.info(
            "First go to Email Dashboard and analyze an email "
            "to initialize the vector store."
        )

    else:

        with st.form("rag_search_form"):

            question = st.text_input(
                "Ask your email",
                placeholder="Example: What is the proposed deadline?"
            )

            search_button = st.form_submit_button(
                "🔎 Search Email",
                use_container_width=True
            )

        if search_button:

            if question.strip():

                with st.spinner("Searching email knowledge base..."):

                    results = st.session_state.retriever.invoke(question)

                    st.session_state.last_question = question
                    st.session_state.search_results = results

        if st.session_state.last_question:

            st.markdown("### Search Results")

            st.markdown(
                f"**Your question:** {st.session_state.last_question}"
            )

            results = st.session_state.search_results

            if results:

                for index, doc in enumerate(results):

                    st.markdown(
                        f"""
                        <div class="content-card">
                            <span style="color:#a78bfa;">
                                RETRIEVED CHUNK {index + 1}
                            </span>
                            <p style="margin-top:12px;">
                                {doc.page_content}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            else:

                st.warning("No relevant email content found.")


# ==========================================
# AI REPLY ASSISTANT
# ==========================================

elif page == "AI Reply Assistant":

    st.markdown("## ✉️ AI Reply Assistant")

    st.markdown(
        "Generate professional replies and approve or regenerate them."
    )

    if not st.session_state.processed:

        st.info(
            "Please analyze an email from the Email Dashboard first."
        )

    else:

        st.markdown("### Generated Reply")

        st.markdown(
            """
            <div style="
                background:linear-gradient(120deg,#1b2942,#17243a);
                border:1px solid #46577b;
                padding:18px;
                border-radius:14px;
                margin-bottom:15px;
            ">
                <span style="color:#a78bfa;font-weight:700;">
                    ✨ AI GENERATED RESPONSE
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

        edited_reply = st.text_area(
            "Review and edit the suggested reply",
            value=st.session_state.reply,
            height=240,
            key="reply_editor"
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "✅ Approve Reply",
                use_container_width=True
            ):

                st.session_state.reply = edited_reply
                st.session_state.accepted = True

                st.success("Reply approved successfully!")

        with col2:

            if st.button(
                "🔄 Regenerate Reply",
                use_container_width=True
            ):

                st.session_state.reply = edited_reply
                st.session_state.accepted = False

                st.session_state.regenerate_requested = True

        if st.session_state.get("regenerate_requested", False):

            feedback = st.text_area(
                "What changes would you like?",
                placeholder=(
                    "Example: Make it shorter, more formal, "
                    "or mention the January 15 deadline."
                ),
                key="reply_feedback"
            )

            if st.button(
                "✨ Generate New Reply",
                use_container_width=True
            ):

                if not feedback.strip():

                    st.warning("Please provide some feedback.")

                else:

                    try:

                        with st.spinner("Generating improved reply..."):

                            new_reply = regenerate(
                                st.session_state.summary,
                                feedback
                            )

                            st.session_state.reply = new_reply
                            st.session_state.regenerate_requested = False

                        st.success("New reply generated!")

                        st.rerun()

                    except Exception as e:

                        st.error(f"Reply generation failed: {str(e)}")


        if st.session_state.accepted:

            st.success("Human approval received. Reply is ready.")

            st.download_button(
                "📥 Download Approved Reply",
                data=st.session_state.reply,
                file_name="approved_email_reply.txt",
                mime="text/plain",
                use_container_width=True
            )

            st.caption(
                "This approves and exports the reply; "
                "it does not send an email."
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    Built with ❤️ using Streamlit, LangChain, Groq and ChromaDB
    <br>
    MAILMIND · AI EMAIL INTELLIGENCE
</div>
""", unsafe_allow_html=True)
