"""DreamsApi.dream_interpret (POST /v1/dreams/interpret), tested against a real
HTTP server: the request body the SDK sends and the typed answer it builds."""

import json
import threading
from typing import Any, Dict
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from pydantic import ValidationError

from asterwise import (
    ApiClient,
    ApiResponseDreamInterpretResponse,
    Configuration,
    DreamInterpretRequest,
    DreamsApi,
)
from asterwise.exceptions import UnprocessableEntityException

SNAKE = {
    "label": "Snake",
    "slug": "snake",
    "name": "Snake",
    "aliases": ["snakes", "serpent"],
    "category": "animals",
    "traditional_meaning": "A warning of hidden trouble.",
    "jungian_meaning": "Transformation and renewal.",
    "jungian_archetype": "Shadow",
    "jungian_archetype_id": "shadow",
    "jungian_archetype_label": "Shadow",
    "vedic_meaning": "Being bitten by a snake brings wealth.",
    "vedic_in_texts": True,
    "vedic_auspicious": True,
    "traditions_agree": "conflict",
    "traditions_agree_label": "Conflict",
    "emotional_tone": "warning",
    "emotional_tone_label": "Warning",
    "themes": ["danger", "renewal"],
    "context_variants": [{"context": "Killing a snake", "meaning": "You overcome a rival."}],
    "related_symbols": ["serpent-bite", "lizard", "dragon", "worm"],
}

ANSWER = {
    "symbols_found": 1,
    "matches": [
        {
            "slug": "snake",
            "name": "Snake",
            "label": "Snake",
            "matched_words": ["snake"],
            "word_position": 3,
            "matching_situations": [{"context": "Killing a snake", "meaning": "You overcome a rival."}],
            "symbol": SNAKE,
        }
    ],
    "tone_counts": {"warning": 1},
}


@pytest.fixture()
def server():
    seen: Dict[str, Any] = {}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers.get("Content-Length", "0"))
            seen["path"] = self.path
            seen["auth"] = self.headers.get("Authorization")
            seen["content_type"] = self.headers.get("Content-Type")
            seen["body"] = json.loads(self.rfile.read(length) or b"null")
            if not seen["body"].get("text"):
                status, body = 422, {"success": False, "error": "validation_error", "message": "text is required"}
            else:
                status, body = 200, {"success": True, "message": "success", "data": ANSWER}
            raw = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}", seen
    httpd.shutdown()


def _api(host: str) -> DreamsApi:
    return DreamsApi(ApiClient(Configuration(host=host, access_token="good")))


def test_dream_interpret_posts_the_text_and_returns_the_typed_answer(server):
    host, seen = server
    res = _api(host).dream_interpret(
        DreamInterpretRequest(text="I was killing a snake in a garden", max_symbols=5)
    )

    assert isinstance(res, ApiResponseDreamInterpretResponse)
    assert seen["path"] == "/v1/dreams/interpret"
    assert seen["auth"] == "Bearer good"
    assert seen["content_type"] == "application/json"
    assert seen["body"] == {"text": "I was killing a snake in a garden", "max_symbols": 5}

    data = res.data
    assert data.symbols_found == 1
    assert data.tone_counts == {"warning": 1}
    match = data.matches[0]
    assert (match.slug, match.word_position, match.matched_words) == ("snake", 3, ["snake"])
    assert match.matching_situations[0].context == "Killing a snake"
    assert match.symbol.traditional_meaning == "A warning of hidden trouble."
    assert match.symbol.aliases == ["snakes", "serpent"]
    assert match.symbol.vedic_in_texts is True
    assert data.to_dict() == ANSWER


def test_max_symbols_is_optional(server):
    host, seen = server
    _api(host).dream_interpret(DreamInterpretRequest(text="a snake"))
    assert seen["body"]["text"] == "a snake"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"text": ""},
        {"text": "x" * 5001},
        {"text": "a snake", "max_symbols": 0},
        {"text": "a snake", "max_symbols": 26},
    ],
)
def test_request_limits_are_checked_before_sending(kwargs):
    with pytest.raises(ValidationError):
        DreamInterpretRequest(**kwargs)


def test_server_validation_error_raises(server):
    host, _ = server
    api = _api(host)
    with pytest.raises(UnprocessableEntityException):
        # A dict that skips the model's own checks, so the server's 422 is exercised.
        api.dream_interpret_with_http_info(DreamInterpretRequest.model_construct(text=""))
