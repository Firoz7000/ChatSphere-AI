from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from database.db import get_messages


def get_conversation_memory(conversation_id, limit=20):

    history = get_messages(conversation_id)

    # Keep the latest messages
    history = history[-limit:]

    messages = []

    for item in history:

        if item["role"] == "user":
            messages.append(
                HumanMessage(content=item["content"])
            )

        elif item["role"] == "assistant":
            messages.append(
                AIMessage(content=item["content"])
            )

    return messages