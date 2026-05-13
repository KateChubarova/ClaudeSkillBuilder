import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_user_message, chat


messages = []
add_user_message(
    messages,
    "Generate a one sentece moviea idea"
)

answear = chat(messages, temperature=0.0)
print(answear)
