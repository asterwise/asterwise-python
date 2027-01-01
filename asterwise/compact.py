"""Which model an answer is read into (hand-written, used by the generated Western methods).

With ``compact=True`` the API leaves out what its answer already says somewhere
else, so the answer no longer fits the full model. It is read into
``CompactAnswer``, whose ``data`` is a plain dict, exactly as the API sent it.
See https://docs.asterwise.com/reference/compact-answers/.
"""

from typing import Any


def answer_model(request: Any, full: str) -> str:
    """The name of the model for the answer to ``request``; ``full`` is the model of a full answer."""
    return "CompactAnswer" if getattr(request, "compact", None) else full
