import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_user_message, add_assistant_message, chat
import json


messages = []

add_user_message(messages, "Generate a very short EventBridge rule as JSON. Respond with only the raw JSON, no explanation, no code fences.")
# add_assistant_message(messages, "```json")

text = chat(messages)
print(text)
print("---------")

# Clean up and parse the JSON
clean_json = json.loads(text.strip())
print(clean_json)
