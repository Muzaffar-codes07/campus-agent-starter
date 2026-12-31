"""Session 1: your first agent. Fill in the five gaps marked TODO.

    python check.py 1       tests your code. It needs no key and no internet
    python loop.py          runs it for real
"""
import sys

from google.genai import types

from campus_data import NOTICES
from gemini import ask


# Part 1: the tool. An ordinary function. This one is done.
def search_notices(query: str) -> dict:
    words = query.lower().split()
    hits = [n["text"] for n in NOTICES
            if any(w in n["text"].lower() for w in words)]
    return {"notices": hits}


# Part 2: what the model sees. It never sees the code above.
SEARCH_NOTICES = types.FunctionDeclaration(
    name="search_notices",
    description="",         # TODO 1, describe: what it does and when to use it
    parameters_json_schema={
        "type": "object",
        "properties": {"query": {
            "type": "string",
            "description": "One or two key words, such as library"}},
        "required": ["query"],
    },
)

CONFIG = types.GenerateContentConfig(
    system_instruction="You are a campus agent. Answer in one or two "
                       "sentences. If you do not know, say so. Never guess.",
    tools=[types.Tool(function_declarations=[SEARCH_NOTICES])],
)


def as_response(call, result):
    """Pack a result so the model can match it to its own request."""
    return types.Part(function_response=types.FunctionResponse(
        id=call.id, name=call.name, response=result))


# Part 3: the loop. Decide, act, observe, repeat.
def run(task, max_steps=6):
    history = [types.UserContent(task)]
    for step in range(1, max_steps + 1):
        # TODO 2, decide: ask the model, with the whole history and CONFIG.
        #                 Then add its own message to the history.

        # TODO 3, stop:   if the message holds no tool call, return the text.

        # TODO 4, act:    run search_notices for each call, and print the step.

        # TODO 5, observe: pack each result with as_response, and add them all
        #                  to the history as one user message.
        pass
    return "Stopped: step limit reached."


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "When does the library close on Friday?"
    print("task:", question)
    print("answer:", run(question))
