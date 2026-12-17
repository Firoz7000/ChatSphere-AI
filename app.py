import streamlit as st

from config import DEFAULT_MODEL

from database.db import (
    initialize_database,
    create_conversation,
    get_conversations,
    get_messages,
    save_message,
    delete_conversation
)

from backend.memory import get_conversation_memory
from backend.chatbot import generate_response


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="ChatSphere AI",
    page_icon="🤖",
    layout="wide"
)

initialize_database()


# --------------------------------
# SESSION STATE
# --------------------------------

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🤖 ChatSphere AI")

st.sidebar.caption("Your intelligent AI assistant")

st.sidebar.divider()

# Model selection
model_name = st.sidebar.text_input(
    "OpenRouter Model ID",
    value=DEFAULT_MODEL,
    help="Enter a model ID supported by OpenRouter."
)

st.sidebar.caption(
    "Example: openai/gpt-4o-mini"
)

st.sidebar.divider()

# New chat
if st.sidebar.button(
    "➕ New Chat",
    use_container_width=True
):

    st.session_state.conversation_id = create_conversation()

    st.rerun()


# Chat history
st.sidebar.subheader("Your Conversations")

conversations = get_conversations()

for conversation in conversations:

    conversation_id = conversation["id"]

    title = conversation["title"]

    if st.sidebar.button(
        f"💬 {title}",
        key=f"chat_{conversation_id}",
        use_container_width=True
    ):

        st.session_state.conversation_id = conversation_id

        st.rerun()


# Delete current chat
if st.session_state.conversation_id is not None:

    if st.sidebar.button(
        "🗑️ Delete Current Chat",
        use_container_width=True
    ):

        delete_conversation(
            st.session_state.conversation_id
        )

        st.session_state.conversation_id = None

        st.rerun()


# --------------------------------
# MAIN CHAT INTERFACE
# --------------------------------

st.title("ChatSphere AI")

st.caption(
    "An advanced conversational AI powered by LangChain and OpenRouter."
)


# Create first conversation automatically
if st.session_state.conversation_id is None:

    st.info("Start a new conversation by sending a message.")

    if st.button("Start New Chat"):

        st.session_state.conversation_id = create_conversation()

        st.rerun()


# --------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------

else:

    conversation_id = st.session_state.conversation_id

    chat_history = get_messages(conversation_id)

    for message in chat_history:

        role = message["role"]

        with st.chat_message(role):

            st.markdown(message["content"])


    # --------------------------------
    # USER INPUT
    # --------------------------------

    user_input = st.chat_input(
        "Ask ChatSphere anything..."
    )

    if user_input:

        # Get previous conversation context
        conversation_history = get_conversation_memory(
            conversation_id
        )

        # Save user message
        save_message(
            conversation_id,
            "user",
            user_input
        )

        # Display user message
        with st.chat_message("user"):

            st.markdown(user_input)


        # Generate AI response
        with st.chat_message("assistant"):

            response_placeholder = st.empty()

            full_response = ""

            try:

                for chunk in generate_response(
                    user_input,
                    conversation_history,
                    model_name
                ):

                    full_response += chunk

                    response_placeholder.markdown(
                        full_response + "▌"
                    )

                response_placeholder.markdown(
                    full_response
                )

                # Save AI response
                save_message(
                    conversation_id,
                    "assistant",
                    full_response
                )

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )