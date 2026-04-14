import streamlit as st
import hf_api

st.set_page_config(page_title="AI Multi-Tool Hub", page_icon="🧩", layout="centered")

# Hide Streamlit's default header, Deploy button, and Main menu
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.title("🧩 AI Multi-Tool Hub")
st.markdown("Explore three AI-powered utilities in one single application.")

# Create the three tabs
summary_tab, idea_tab, chat_tab = st.tabs(["📝 Text Summarizer", "💡 Idea Generator", "💬 Simple Chatbot"])

# --- TAB 1: Text Summarizer ---
with summary_tab:
    st.header("Text Summarizer")
    st.markdown("Paste long blocks of text below to receive a concise summary using the **BART** model.")
    
    text_to_summarize = st.text_area("Input Text", height=250, placeholder="Paste your text here...")
    
    if st.button("Summarize Text", type="primary"):
        if not text_to_summarize.strip():
            st.warning("Please enter some text to summarize.")
        else:
            with st.spinner("Summarizing text..."):
                summary = hf_api.summarize_text(text_to_summarize)
                st.subheader("Summary:")
                st.info(summary)

# --- TAB 2: Idea Generator ---
with idea_tab:
    st.header("Idea Generator")
    st.markdown("Feeling stuck? Give the AI a topic and it will brainstorm fresh ideas for you.")
    
    topic = st.text_input("What is the topic?", placeholder="e.g., A marketing campaign for a sustainable shoe brand")
    
    if st.button("Generate Ideas", type="primary"):
        if not topic.strip():
            st.warning("Please enter a topic first.")
        else:
            with st.spinner("Brainstorming..."):
                ideas = hf_api.generate_ideas(topic)
                st.subheader("Generated Ideas:")
                st.write(ideas)

# --- TAB 3: Simple Chatbot ---
with chat_tab:
    st.header("Simple Chatbot")
    st.markdown("Have a conversation with an AI assistant.")
    
    # Initialize session state for chat history if it doesn't exist
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful and friendly AI assistant."}
        ]

    # Container for chatting
    chat_container = st.container()
    
    with chat_container:
        # Display chat history (skipping the underlying system prompt)
        for message in st.session_state.messages:
            if message["role"] != "system":
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

    # Chat input at the bottom of the tab
    if prompt := st.chat_input("Message the bot..."):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message instantly
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)

            # Get and display assistant response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = hf_api.chat(st.session_state.messages)
                    st.markdown(response)
            
        # Add assistant message to state
        st.session_state.messages.append({"role": "assistant", "content": response})
