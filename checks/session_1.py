"""Session 1: is the loop right? A pretend model plays the other side."""
import contextlib
import copy
import io
from types import SimpleNamespace

from google.genai import types

from check import Wrong

FILE = "loop.py"
QUESTION = "When does the library close on Friday?"
ANSWER = "It closes at 5 PM on Friday."


def say(words):
    return types.Part(text=words)


def want(query, number=1):
    return types.Part(function_call=types.FunctionCall(
        id=f"call-{number}", name="search_notices", args={"query": query}))


def play(*messages, max_steps=6):
    """Runs their loop. The pretend model sends messages, then repeats the last.

    Returns the answer, a copy of the history at each request, and the searches.
    """
    import loop
    seen, searches = [], []
    real_ask, real_search = loop.ask, loop.search_notices

    def ask(history, config=None, **_):
        if len(seen) >= 30:
            raise Wrong("Your loop never stops. Count the steps with "
                        "range(1, max_steps + 1).")
        if config is not loop.CONFIG:
            raise Wrong("Call ask(history, CONFIG). Without CONFIG the model "
                        "does not know it has a tool.")
        seen.append(copy.deepcopy(list(history)))
        parts = messages[min(len(seen), len(messages)) - 1]
        text = "".join(p.text for p in parts if p.text) or None
        return SimpleNamespace(text=text, candidates=[SimpleNamespace(
            content=types.Content(role="model", parts=list(parts)))])

    def search_notices(query):
        searches.append(query)
        return real_search(query)

    loop.ask, loop.search_notices = ask, search_notices
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            answer = loop.run(QUESTION, max_steps=max_steps)
    finally:
        loop.ask, loop.search_notices = real_ask, real_search
    return answer, seen, searches


def results_in(history):
    return [p.function_response for c in history for p in c.parts or []
            if p.function_response]


def describe():
    import loop
    if len((loop.SEARCH_NOTICES.description or "").split()) < 5:
        raise Wrong("The description is empty or very short. The model picks a "
                    "tool by this sentence, so say what it does and when to use "
                    "it.")


def decide():
    _, seen, _ = play([say(ANSWER)])
    if not seen:
        raise Wrong("Your loop never asked the model. Call ask(history, CONFIG) "
                    "inside the for loop.")
    _, seen, _ = play([want("library")], [say(ANSWER)])
    if len(seen) > 1 and not any(c.role == "model" for c in seen[1]):
        raise Wrong("The model's own message is missing from the history, so it "
                    "forgets what it asked for. Add history.append(message).")


def stop():
    answer, seen, _ = play([say(ANSWER)])
    if answer != ANSWER or len(seen) != 1:
        raise Wrong("The model answered without asking for a tool, so the loop "
                    "should end there with: return reply.text")


def act():
    _, _, searches = play([want("library")], [say(ANSWER)])
    if not searches:
        raise Wrong("The model asked for a tool and nothing ran. Call "
                    "search_notices(**call.args) for each call.")
    if searches[0] != "library":
        raise Wrong(f"The model asked to search for 'library', but your code "
                    f"searched for {searches[0]!r}. Use call.args.")


def observe():
    answer, seen, _ = play([want("library")], [say(ANSWER)])
    results = results_in(seen[1]) if len(seen) > 1 else []
    if not results:
        raise Wrong("The model never saw the result, so it will ask again. Add "
                    "one user message with your as_response parts to the history.")
    if results[0].id != "call-1" or "5 PM" not in str(results[0].response):
        raise Wrong("A result reached the model, but not the right one. Use "
                    "as_response(call, result) with this call and its result.")
    if answer != ANSWER:
        raise Wrong("After the result comes back, the loop should ask again and "
                    "return the model's answer.")
    _, seen, _ = play([want("library", 1), want("canteen", 2)], [say(ANSWER)])
    if len(results_in(seen[1])) != 2:
        raise Wrong("The model asked for two tools in one message and got "
                    f"{len(results_in(seen[1]))} result back. Go through every "
                    "call before you add to the history.")


def limit():
    answer, seen, _ = play([want("library")], max_steps=3)
    if len(seen) != 3 or "Stopped" not in str(answer):
        raise Wrong("The model kept asking for tools. With max_steps=3 the loop "
                    f"should ask 3 times and stop, but it asked {len(seen)} "
                    "times.")


CHECKS = [("TODO 1, describe the tool", describe), ("TODO 2, decide", decide),
          ("TODO 3, stop", stop), ("TODO 4, act", act),
          ("TODO 5, observe", observe), ("The step limit", limit)]
