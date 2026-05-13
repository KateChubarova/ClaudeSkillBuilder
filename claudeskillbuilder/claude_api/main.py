import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_assistant_message, add_user_message, chat


system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""


# Start with an empty message list
messages = []

# Add the initial user question
add_user_message(messages, "how do i solve 5x+3=2 for x?")

# Get Claude's response
answer = chat(messages)

print(answer)

# Add Claude's response to the conversation history
add_assistant_message(messages, answer)

# Add a follow-up question
add_user_message(messages, "Write another sentence")

# Get the follow-up response with full context
final_answer = chat(messages)

print(final_answer)
