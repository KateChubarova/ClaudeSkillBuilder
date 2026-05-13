import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_assistant_message, add_user_message, chat

messages = []

add_user_message(
    messages,
    "Write a Python function that checks a string for duplicate characters."
)

answear = chat(messages, system="You are a python engineer who wtites very concise code")
print(answear)
