import csv
import os
from datetime import datetime

MEMORY_FILE = "chat_memory.csv"


def initialize_memory():
    """
    Create the CSV file if it does not exist.
    """

    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow([
                "conversation_id",
                "role",
                "message",
                "timestamp"
            ])


def save_message(conversation_id, role, message):
    """
    Save a message and keep only the latest 10
    messages for each conversation.
    """

    initialize_memory()

    rows = []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            rows.append(row)

    rows.append({
        "conversation_id": str(conversation_id),
        "role": role,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    current_conversation = [
        row for row in rows
        if row["conversation_id"] == str(conversation_id)
    ]

    other_conversations = [
        row for row in rows
        if row["conversation_id"] != str(conversation_id)
    ]

    current_conversation = current_conversation[-10:]

    updated_rows = other_conversations + current_conversation

    with open(MEMORY_FILE, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "conversation_id",
                "role",
                "message",
                "timestamp"
            ]
        )

        writer.writeheader()

        writer.writerows(updated_rows)

def get_recent_memory(conversation_id, limit=10):
    """
    Return only the latest messages from the current conversation.
    """

    initialize_memory()

    history = []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:

        reader = csv.DictReader(f)

        for row in reader:

            if row["conversation_id"] == str(conversation_id):
                history.append(row)

    return history[-limit:]


def memory_to_text(conversation_id, limit=10):
    """
    Convert conversation history into text for the LLM.
    """

    history = get_recent_memory(conversation_id, limit)

    conversation = ""

    for item in history:

        conversation += (
            f"{item['role'].capitalize()}: "
            f"{item['message']}\n"
        )

    return conversation


def clear_conversation(conversation_id):
    """
    Remove one conversation from memory.
    """

    initialize_memory()

    rows = []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:

        reader = csv.DictReader(f)

        for row in reader:

            if row["conversation_id"] != str(conversation_id):
                rows.append(row)

    with open(MEMORY_FILE, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "conversation_id",
                "role",
                "message",
                "timestamp"
            ]
        )

        writer.writeheader()

        writer.writerows(rows)