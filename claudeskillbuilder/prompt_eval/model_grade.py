import json

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from helpers import add_assistant_message, add_user_message, chat

def grade_by_model(test_case, output):
    eval_prompt = f"""
    You are an expert code reviewer. Evaluate this AI-generated solution.

    Task: {test_case["task"]}
    Solution: {output}

    Provide your evaluation as a structured JSON object with:
    - "strengths": An array of 1-3 key strengths
    - "weaknesses": An array of 1-3 key areas for improvement
    - "reasoning": A concise explanation of your assessment
    - "score": A number between 1-10

    Respond with only the raw JSON object, no explanation, no code fences.
    """

    messages = []
    add_user_message(messages, eval_prompt)
    eval_text = chat(messages)
    clean = eval_text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(clean)