import os
import json
import requests
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT
from memory import memory_to_text

# ----------------------------------------
# Load Environment Variables
# ----------------------------------------

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

# ----------------------------------------
# Load College Knowledge Base
# ----------------------------------------

with open("college_data.json", "r", encoding="utf-8") as f:
    college_data = json.load(f)

college_context = json.dumps(college_data, indent=2)


# ----------------------------------------
# Chatbot Function
# ----------------------------------------

def ask_bot(user_input, conversation_id, analytics_result=None):

    # Last 10 messages from current conversation
    conversation_history = memory_to_text(
        conversation_id,
        limit=10
    )

    # ==================================================
    # Analytics Prompt
    # ==================================================

    if analytics_result is not None:

        prompt = f"""
{SYSTEM_PROMPT}

You are a College Admission Analytics Assistant.

The statistics below were generated directly from the college database.

Database Analytics:

{json.dumps(analytics_result, indent=2)}

Rules:

1. Answer ONLY using the analytics data provided.

2. Never change the numbers.

3. Never estimate or invent statistics.

4. Explain the numbers in simple English.

5. If the user asks for insights, provide observations based ONLY on these numbers.

6. if info is missing use the provided info to make up the naswe
Conversation History:
{conversation_history}

User Question:
{user_input}
"""
    else:

        prompt = f"""
{SYSTEM_PROMPT}

You are provided with the official college information below.

IMPORTANT RULES

1. Answer ONLY using the provided college information.

2. You may combine information from different sections.

3. You may perform simple reasoning.

Examples:

- Compare eligibility.
- Recommend courses.
- Determine admission eligibility.
- Summarize information.

4. Never invent facts.

5. If the answer is not explicitly available but can be logically derived from the provided information, do so.

6. If the answer cannot be determined, reply:

"You can find more about it on college website"

Conversation History:
{conversation_history}

College Information:

{college_context}

Current User Question:

{user_input}
"""


    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "College Admission Assistant"
    }

    payload = {
        "model": "google/gemma-4-31b-it",
        "messages": [
            {
                "role": "system",
                "content": "You are a professional AI College Admission Assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": 500
    }

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"].strip()

    except Exception as e:

        return f"Error: {str(e)}"