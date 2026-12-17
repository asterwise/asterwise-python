"""Answers still parse once the API stops sending deprecated fields.

tests/fixtures/deprecated_field_responses.json holds real API answers
(written by asterwise-api tests/test_deprecated_fields.py) and, for each, the
deprecated fields the API will stop sending. Every answer is served by a local
HTTP server and fetched through the real SDK call twice: as the API sends it
today, and without those fields. Both must give the typed answer.

Why: until 0.21.0, ``breakdown`` (matchmaking), ``max_per_koota`` (Dashakoot)
and ``origins`` (crystals) were required, so these calls would have failed
with a ValidationError the day the API removed the fields.
"""

from __future__ import annotations

import copy
import inspect
import json
import threading
import typing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Dict, List, Tuple
from urllib.parse import urlsplit

import pytest
from pydantic import BaseModel

import asterwise.api as api_package
from asterwise import ApiClient, Configuration

FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures" / "deprecated_field_responses.json").read_text(encoding="utf-8")
)
CASES = FIXTURE["cases"]


def _walk(node: Any, parts: List[str], found: List[Tuple[dict, str]]) -> None:
    if not parts:
        return
    head, rest = parts[0], parts[1:]
    if head == "*":
        for value in node.values():
            _walk(value, rest, found)
        return
    is_list = head.endswith("[]")
    key = head[:-2] if is_list else head
    if not isinstance(node, dict) or key not in node:
        return
    if not rest:
        found.append((node, key))
    elif is_list:
        for item in node[key]:
            _walk(item, rest, found)
    else:
        _walk(node[key], rest, found)


def strip(body: Dict[str, Any], paths: List[str]) -> Tuple[Dict[str, Any], int]:
    """The answer without the fields at ``paths`` (a.b, a[].b, a.*.b), and how many were taken out."""
    out = copy.deepcopy(body)
    removed = 0
    for path in paths:
        found: List[Tuple[dict, str]] = []
        _walk(out, path.split("."), found)
        for parent, key in found:
            del parent[key]
            removed += 1
    return out, removed


@pytest.fixture(scope="module")
def server():
    state: Dict[str, Any] = {}

    class Handler(BaseHTTPRequestHandler):
        def _answer(self):
            length = int(self.headers.get("Content-Length") or 0)
            if length:
                self.rfile.read(length)
            state["method"], state["path"] = self.command, urlsplit(self.path).path
            raw = json.dumps(state["body"]).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        do_GET = do_POST = _answer

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}", state
    httpd.shutdown()


def _method(host: str, operation_id: str):
    for name in dir(api_package):
        cls = getattr(api_package, name)
        if inspect.isclass(cls) and name.endswith("Api") and hasattr(cls, operation_id):
            return getattr(cls(ApiClient(Configuration(host=host, access_token="test"))), operation_id)
    raise AssertionError(f"no SDK method for operation {operation_id}")


def _model(annotation: Any):
    """The pydantic model inside Annotated[...] / Optional[...], if any."""
    for arg in (annotation, *typing.get_args(annotation)):
        if inspect.isclass(arg) and issubclass(arg, BaseModel):
            return arg
        if typing.get_args(arg):
            found = _model(arg)
            if found is not None:
                return found
    return None


def _kwargs(method, case: Dict[str, Any]) -> Dict[str, Any]:
    hints = typing.get_type_hints(method, include_extras=True)
    kwargs: Dict[str, Any] = {}
    for name, param in inspect.signature(method).parameters.items():
        if name.startswith("_"):
            continue
        if name in case["path_params"]:
            kwargs[name] = case["path_params"][name]
        elif case["body"] is not None and _model(hints.get(name)) is not None:
            kwargs[name] = _model(hints[name]).from_dict(case["body"])
        elif param.default is inspect.Parameter.empty:
            raise AssertionError(f"{case['id']}: no value for required argument {name}")
    return kwargs


def test_the_fixture_covers_every_field_the_api_will_remove():
    stripped = {path for case in CASES for path in case["strip"]}
    assert {"data.breakdown", "data.max_per_koota", "data.origins", "data.crystals[].origins"} <= stripped


@pytest.mark.parametrize("without_deprecated", [False, True], ids=["as-sent-today", "deprecated-fields-removed"])
@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_answer_parses_with_and_without_deprecated_fields(server, case, without_deprecated):
    host, state = server
    body, removed = strip(case["response"], case["strip"])
    if without_deprecated:
        assert removed, f"{case['id']}: the fixture answer holds none of {case['strip']}"
    else:
        body = case["response"]
    state["body"] = body

    method = _method(host, case["operation_id"])
    res = method(**_kwargs(method, case))

    assert (state["method"], state["path"]) == (case["method"], case["path"])
    assert isinstance(res, BaseModel) and res.data is not None
    # The typed answer has the deprecated fields when the API sent them, and
    # None (or nothing) when it did not.
    found: List[Tuple[dict, str]] = []
    for path in case["strip"]:
        _walk({"data": res.data.to_dict()}, path.split("."), found)
    values = [parent[key] for parent, key in found]
    if without_deprecated:
        assert all(v is None for v in values), values
    else:
        assert values and all(v is not None for v in values)
