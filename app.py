# import streamlit as st
# from BackendLogic import PDFChatAssistant #Backend logic
#
# st.set_page_config(page_title="PDF Chat Assistant", page_icon="📘", layout="wide")
#
# # --- Header ---
# st.title("📘 Chat with your PDF")
# st.caption("Upload a PDF and ask anything from it")
#
# # --- Upload Section ---
# uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])
# if uploaded_file:
#     #Only process once per file
#     if "assistant" not in st.session_state or st.session_state.pdf_name != uploaded_file.name:
#         with st.spinner("Processing PDF..."):
#             st.session_state.assistant = PDFChatAssistant(uploaded_file)
#             st.session_state.pdf_name = uploaded_file.name
#         st.success("PDF processed successfully! You can start chatting below 👇")
#     else:
#         st.info(f"Using cached PDF: {st.session_state.pdf_name}")
#     assistant = st.session_state.assistant
#
#     # --- Chat Interface ---
#     if "messages" not in st.session_state:
#         st.session_state.messages = []
#
#     # Display previous messages
#     for msg in st.session_state.messages:
#         with st.chat_message(msg["role"]):
#             st.markdown(msg["content"])
#
#     # User input
#     if prompt := st.chat_input("Ask a question about your PDF"):
#         # Display user message
#         st.chat_message("user").markdown(prompt)
#         st.session_state.messages.append({"role": "user", "content": prompt})
#
#         # Get model response
#         with st.chat_message("assistant"):
#             placeholder = st.empty()
#             try:
#                 with st.spinner("Thinking..."):
#                     answer = assistant.query(prompt)
#             except Exception as e:
#                 answer = f"⚠️ Error while generating response: {e}"
#             placeholder.markdown(answer)
#         st.session_state.messages.append({"role": "assistant", "content": answer})

import streamlit as st
from BackendLogic import PDFChatAssistant

# --- Page Configuration ---
st.set_page_config(
    page_title="MedInsight AI | Medical Report Assistant",
    page_icon="🧬",
    layout="wide"
)

# --- Custom Medical Styling (CSS) ---
st.markdown("""
    <style>
    /* Main Background and Font */
    .stApp {
        background-color: #0e1117;
        font-family: 'Inter', -apple-system, sans-serif;
    }

    /* Header Styling */
    .main-header {
        font-size: 2.5rem;
        font-weight: 800;
        color: #00d4ff;
        text-shadow: 0px 0px 15px rgba(0, 212, 255, 0.3);
        margin-bottom: 0.1rem;
    }

    .sub-header {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    /* File Uploader Customization */
    section[data-testid="stFileUploadDropzone"] {
        border: 2px dashed #1e293b;
        background-color: #1a1f2e;
        border-radius: 15px;
    }

    /* Sidebar / Info Box styling */
    .stAlert {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        color: #e2e8f0;
    }

    /* Chat Input Styling */
    .stChatInput {
        border-top: 1px solid #334155;
        padding-top: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar / Navigation ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2861/2861788.png", width=80)
    st.markdown("## **MedInsight AI**")
    st.divider()
    st.markdown("### **Analysis Guidelines**")
    st.info("""
    - Upload clear lab reports or clinical summaries.
    - Ask about specific biomarkers (e.g., 'Explain my Hemoglobin levels').
    - Request summaries of diagnosis codes.
    """)
    st.warning(
        "**Disclaimer:** This AI tool is for informational purposes only. Consult a healthcare professional for clinical decisions.")

# --- Main UI ---
st.markdown('<p class="main-header">🧬 MedInsight Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered Clinical Report Interpretation</p>', unsafe_allow_html=True)

# --- Upload Section ---
uploaded_report = st.file_uploader("Drop your Medical Report (PDF) here", type=["pdf"])

if uploaded_report:
    # Logic remains the same, terminology updated
    if "assistant" not in st.session_state or st.session_state.pdf_name != uploaded_report.name:
        with st.status("🧬 Analyzing Biomarkers & Clinical Context...", expanded=True) as status:
            st.session_state.assistant = PDFChatAssistant(uploaded_report)
            st.session_state.pdf_name = uploaded_report.name
            status.update(label="Analysis Complete!", state="complete", expanded=False)
        st.toast("Report ready for clinical query.")

    assistant = st.session_state.assistant

    # --- Chat History Management ---
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Container for scrollable chat
    chat_container = st.container()

    with chat_container:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar="👨‍⚕️" if msg["role"] == "assistant" else "👤"):
                st.markdown(msg["content"])

    # User input
    if prompt := st.chat_input("Ask about lab values, symptoms, or medication mentioned..."):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container:
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)

            # Generate and display assistant response
            with st.chat_message("assistant", avatar="👨‍⚕️"):
                placeholder = st.empty()
                try:
                    with st.spinner("Consulting medical knowledge base..."):
                        answer = assistant.query(prompt)
                except Exception as e:
                    answer = f"⚠️ **Clinical Error:** Systems unable to parse data: {e}"
                placeholder.markdown(answer)

            st.session_state.messages.append({"role": "assistant", "content": answer})
else:
    # Empty State visual
    st.write("---")
    st.empty()
    st.info("Please upload a medical report to begin the AI consultation.")