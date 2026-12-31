"""The tests for Session 1: is the loop right? A pretend model plays the other side."""
from check import Wrong
from checks.pretend import Model, quiet, results_in, say, swapped, want

FILES = ("loop.py",)            # the files a student works on
NEEDS = ()                      # earlier sessions that must be finished
RUN = "python loop.py"

QUESTION = "When does the library close on Friday?"
ANSWER = "It closes at 5 PM on Friday."
LIBRARY = ("search_notices", {"query": "library"})
CANTEEN = ("search_notices", {"query": "canteen"})


def play(*messages, max_steps=6):
    """Run their loop against these messages.

    Returns the answer, a copy of the history at each request, and the searches.
    """
    import loop
    model = Model(*messages, too_many="Your loop never stops. Count the steps with "
                                      "range(1, max_steps + 1).")
    searches, search = [], loop.search_notices

    def watched(query):
        """The real search, but it also writes down the query."""
        searches.append(query)
        return search(query)

    with swapped(loop, ask=model, search_notices=watched), quiet():
        answer = loop.run(QUESTION, max_steps=max_steps)
    if any(config is not loop.CONFIG for config in model.configs):
        raise Wrong("Call ask(history, CONFIG). Without CONFIG the model does not "
                    "know that it has a tool.")
    return answer, model.seen, searches


# ---- One test for each gap ----

def describe():
    """TODO 1: the description says something."""
    import loop
    if len((loop.SEARCH_NOTICES.description or "").split()) < 5:
        raise Wrong("The description is empty or very short. The model picks a "
                    "tool by this sentence, so say what it does and when to use "
                    "it.")


def decide():
    """TODO 2: the model is asked, and its message joins the history."""
    _, seen, _ = play(say(ANSWER))
    if not seen:
        raise Wrong("Your loop never asked the model. Call ask(history, CONFIG) "
                    "inside the for loop.")
    _, seen, _ = play(want(LIBRARY), say(ANSWER))
    if len(seen) > 1 and not any(c.role == "model" for c in seen[1]):
        raise Wrong("The model's own message is missing from the history, so it "
                    "forgets what it asked for. Add history.append(message).")


def stop():
    """TODO 3: an answer without a tool call ends the loop."""
    answer, seen, _ = play(say(ANSWER))
    if answer != ANSWER or len(seen) != 1:
        raise Wrong("The model answered without asking for a tool, so the loop "
                    "should end there with: return reply.text")


def act():
    """TODO 4: the tool runs with the model's own words."""
    _, _, searches = play(want(LIBRARY), say(ANSWER))
    if not searches:
        raise Wrong("The model asked for a tool and nothing ran. Call "
                    "search_notices(**call.args) for each call.")
    if searches[0] != "library":
        raise Wrong(f"The model asked to search for 'library', but your code "
                    f"searched for {searches[0]!r}. Use call.args.")


def observe():
    """TODO 5: every result goes back, matched to its call."""
    answer, seen, _ = play(want(LIBRARY), say(ANSWER))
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
    _, seen, _ = play(want(LIBRARY, CANTEEN), say(ANSWER))
    if len(results_in(seen[1])) != 2:
        raise Wrong("The model asked for two tools in one message and got "
                    f"{len(results_in(seen[1]))} result back. Go through every "
                    "call before you add to the history.")


def limit():
    """The brake: a model that never finishes is stopped."""
    answer, seen, _ = play(want(LIBRARY), max_steps=3)
    if len(seen) != 3 or "Stopped" not in str(answer):
        raise Wrong("The model kept asking for tools. With max_steps=3 the loop "
                    f"should ask 3 times and stop, but it asked {len(seen)} "
                    "times.")


CHECKS = [("TODO 1, describe the tool", describe), ("TODO 2, decide", decide),
          ("TODO 3, stop", stop), ("TODO 4, act", act),
          ("TODO 5, observe", observe), ("The step limit", limit)]
