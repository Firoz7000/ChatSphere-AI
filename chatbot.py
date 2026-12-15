from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from backend.model_manager import get_chat_model
from backend.prompts import SYSTEM_PROMPT


def generate_response(user_input, conversation_history, model_name):

    llm = get_chat_model(model_name)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    # Add previous conversation
    messages.extend(conversation_history)

    # Add current user message
    messages.append(
        HumanMessage(content=user_input)
    )

    # Stream AI response
    for chunk in llm.stream(messages):

        content = chunk.content

        if isinstance(content, str):
            yield content

        elif isinstance(content, list):
            for item in content:
                if isinstance(item, dict) and item.get("type") == "text":
                    yield item.get("text", "")