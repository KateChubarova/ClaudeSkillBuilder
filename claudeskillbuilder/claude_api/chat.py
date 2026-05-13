import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_assistant_message, add_user_message, chat

system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""


messages = []

# Add the initial user question
add_user_message(messages, input())

# Get Claude's response
answer = chat(messages)
print(answer)

# Add Claude's response to the conversation history
add_assistant_message(messages, answer)

# Add a follow-up question
add_user_message(messages, input())

# Get the follow-up response with full context
final_answer = chat(messages)

print(final_answer)
