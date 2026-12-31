"""Session 1: your first agent. One tool, one loop, no framework.

What it does   Answers a question about the college. The model decides when to
               search the notice board, and this file does the searching.
Your job       Fill in the five gaps marked TODO.
Check it       python check.py 1       needs no key and no internet
Run it         python loop.py
               python loop.py "When are the badminton trials?"
Read it        Part 1: the tool. Part 2: what the model sees. Part 3: the loop.
"""
import sys

from google.genai import types

from campus_data import NOTICES
from gemini import ask


# ---- Part 1: the tool. An ordinary function. This one is done. ----

def search_notices(query: str) -> dict:
    """Return every notice that contains at least one word of the query."""
    words = query.lower().split()
    hits = [n["text"] for n in NOTICES
            if any(w in n["text"].lower() for w in words)]
    return {"notices": hits}


# ---- Part 2: what the model sees. It never sees the code above. ----

# The form for one tool: its name, when to use it, and what to fill in.
SEARCH_NOTICES = types.FunctionDeclaration(
    name="search_notices",
    # TODO 1, describe: say what the tool does and when to use it.
    description="",
    parameters_json_schema={
        "type": "object",
        "properties": {"query": {
            "type": "string",
            "description": "One or two key words, such as library"}},
        "required": ["query"],
    },
)

# Sent with every request: the rules, and the list of tools.
CONFIG = types.GenerateContentConfig(
    system_instruction="You are a campus agent. Answer in one or two "
                       "sentences. If you do not know, say so. Never guess.",
    tools=[types.Tool(function_declarations=[SEARCH_NOTICES])],
)


def as_response(call, result):
    """Pack a result so the model can match it to its own request."""
    return types.Part(function_response=types.FunctionResponse(
        id=call.id, name=call.name, response=result))


# ---- Part 3: the loop. Decide, act, observe, repeat. ----

def run(task, max_steps=6):
    """Work on one task and return the answer.

    The history starts with the question and grows by itself: the model's
    message, then the tool results, then the next message, and so on. The model
    remembers nothing between calls, so the whole history is sent every time.
    """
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
