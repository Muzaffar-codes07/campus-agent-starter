"""A pretend model, so that the tests need no key and no internet.

What it does   Takes the place of ask() in your code. It sends the messages that
               a test gives it, and remembers everything your code sent.
Used by        The session files in this folder.
"""
import contextlib
import copy
import io
from types import SimpleNamespace

from google.genai import types

from check import Wrong


def say(words):
    """A message in which the model answers in words."""
    return [types.Part(text=words)]


def want(*tools):
    """A message in which the model asks for tools: want(("find_bus", {...}))."""
    return [types.Part(function_call=types.FunctionCall(
        id=f"call-{n}", name=name, args=args))
        for n, (name, args) in enumerate(tools, 1)]


class Model:
    """Sends the given messages in order, then repeats the last one."""

    def __init__(self, *messages, too_many="Your loop never stops."):
        """too_many is the hint for a loop that asks 30 times."""
        self.messages, self.too_many = messages, too_many
        self.seen = []                  # a copy of the history at each request
        self.configs = []               # the rules and tools at each request

    def __call__(self, history, config=None, **_):
        """The same job as ask(): take the history, give one message back."""
        if len(self.seen) >= 30:
            raise Wrong(self.too_many)
        self.seen.append(copy.deepcopy(history))
        self.configs.append(config)
        parts = self.messages[min(len(self.seen), len(self.messages)) - 1]
        return SimpleNamespace(
            text="".join(p.text for p in parts if p.text) or None,
            usage_metadata=SimpleNamespace(total_token_count=100),
            candidates=[SimpleNamespace(
                content=types.Content(role="model", parts=list(parts)))])


@contextlib.contextmanager
def swapped(module, **parts):
    """Put pretend parts into a module, and put the real ones back afterwards."""
    real = {name: getattr(module, name) for name in parts}
    for name, part in parts.items():
        setattr(module, name, part)
    try:
        yield
    finally:
        for name, part in real.items():
            setattr(module, name, part)


def quiet():
    """Hide what the student's code prints while a test runs."""
    return contextlib.redirect_stdout(io.StringIO())


def results_in(history):
    """Every tool result in a history."""
    return [p.function_response for c in history for p in c.parts or []
            if p.function_response]
