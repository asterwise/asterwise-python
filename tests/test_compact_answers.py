"""Short answers: one method, two sizes (asterwise/compact.py).

The OpenAPI document describes only the full answer, so scripts/generate.sh
makes the methods read a short one into CompactAnswer. Tested against a real
HTTP server: what the SDK sends and what the caller gets back.
"""

import inspect
import json
import threading
import warnings
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from pydantic import ValidationError

import asterwise
from asterwise import (
    ApiClient,
    ApiResponseSynastryResponse,
    CompactAnswer,
    Configuration,
    TwoChartsRequest,
    TwoPersonRequest,
    WesternAstrologyApi,
    WesternBirthInput,
    WesternEventsRequest,
)
from asterwise.exceptions import ApiException

BIRTH = {"date": "1985-11-12", "time": "06:45", "location": "Mumbai"}
PEOPLE = {"person1": BIRTH, "person2": BIRTH}
CALLS = {
    "western_natal_chart": BIRTH,
    "western_solar_return": {**BIRTH, "year": 2027},
    "western_lunar_return": BIRTH,
    "western_planetary_return": {**BIRTH, "planet": "Jupiter"},
    "western_synastry": PEOPLE,
    "western_composite": PEOPLE,
    "western_progressions_secondary": BIRTH,
    "western_progressions_solar_arc": BIRTH,
    "western_transits_daily": BIRTH,
    "western_transits_weekly": BIRTH,
    "western_transits_monthly": BIRTH,
    "western_events": {**BIRTH, "from_date": "2027-01-01", "days": 31},
    "western_eclipses": {"from_date": "2027-01-01", "to_date": "2027-12-31"},
}
# Fields left out, null as a value, and a map: nothing of it may change on the way.
SHORT = {
    "success": True,
    "message": "success",
    "data": {
        "defaults": {"events": {"kind": "aspect_exact", "depends_on_birth_time": False, "verdict": None}},
        "rules": {"1": {"rule": "Square: a sign of imperfect enmity", "source": "Lilly"}},
        "events": [{"time_local": "2027-01-01T01:45:51+05:30", "planet": "Mercury", "aspect": "square", "verdict": None}],
    },
}
SYNASTRY = {
    "success": True,
    "message": "success",
    "data": {
        "birth_time_provided": True,
        "person1_birth_time_provided": True,
        "person2_birth_time_provided": True,
        "total_aspects": 0,
        "aspects": [],
    },
}


@pytest.fixture()
def server():
    seen = {"answer": SHORT, "status": 200}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            seen["path"] = self.path
            seen["body"] = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            raw = json.dumps(seen["answer"]).encode()
            self.send_response(seen["status"])
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    seen["api"] = WesternAstrologyApi(ApiClient(Configuration(host=f"http://127.0.0.1:{httpd.server_port}", access_token="key")))
    yield seen
    httpd.shutdown()


def test_every_call_with_compact_is_listed_here():
    """A call that gains ``compact`` in the API must be added to CALLS."""
    found = set()
    for api in vars(asterwise).values():
        if not (inspect.isclass(api) and api.__name__.endswith("Api")):
            continue
        for name, method in inspect.getmembers(api, inspect.isfunction):
            if name.startswith("_") or name.endswith(("_with_http_info", "_without_preload_content")):
                continue
            for parameter in inspect.signature(method).parameters.values():
                if "compact" in getattr(parameter.annotation, "model_fields", {}) or parameter.name == "two_person_request" and "TwoChartsRequest" in str(parameter.annotation):
                    found.add(name)
    assert found == set(CALLS)


@pytest.mark.parametrize("name", CALLS)
def test_a_short_answer_arrives_as_the_api_sent_it(server, name):
    answer = getattr(server["api"], name)({**CALLS[name], "compact": True})
    assert server["body"]["compact"] is True
    assert isinstance(answer, CompactAnswer)
    assert answer.data == SHORT["data"]
    with_info = getattr(server["api"], name + "_with_http_info")({**CALLS[name], "compact": True})
    assert with_info.status_code == 200
    assert with_info.data == answer


def test_it_goes_back_to_json_with_its_nulls(server):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        answer = server["api"].western_events(WesternEventsRequest(**CALLS["western_events"], compact=True))
        assert json.loads(answer.to_json()) == answer.to_dict()
        assert answer.to_dict()["data"] == SHORT["data"]
        assert CompactAnswer.from_json(answer.to_json()) == answer


@pytest.mark.parametrize("compact", [{}, {"compact": False}])
def test_without_compact_the_answer_is_typed(server, compact):
    server["answer"] = SYNASTRY
    answer = server["api"].western_synastry({**PEOPLE, **compact})
    assert isinstance(answer, ApiResponseSynastryResponse)
    assert answer.data.total_aspects == 0


def test_an_error_is_still_an_error(server):
    server.update(status=422, answer={
        "success": False, "error": "validation_error", "message": "No", "doc_url": "https://docs.asterwise.com/errors/validation_error/",
    })
    with pytest.raises(ApiException) as error:
        server["api"].western_events({**CALLS["western_events"], "compact": True})
    assert error.value.status == 422
    assert error.value.data.error.value == "validation_error"


NO_MAX_ORB = {"western_progressions_secondary", "western_progressions_solar_arc", "western_events"}
WRONG = [(name, {"compact": value}) for name in CALLS for value in ("true", 1)]
WRONG += [(name, {"max_orb": value}) for name in CALLS if name not in NO_MAX_ORB for value in (99, -1, "2")]


@pytest.mark.parametrize(("name", "wrong"), WRONG)
def test_a_wrong_value_is_refused_and_not_dropped(server, name, wrong):
    with pytest.raises(ValidationError):
        getattr(server["api"], name)({**CALLS[name], **wrong})
    assert "body" not in server


def test_filters_are_sent(server):
    server["api"].western_events(
        WesternEventsRequest(**CALLS["western_events"], planets=["Jupiter"], kinds=["station"], compact=True)
    )
    assert (server["body"]["planets"], server["body"]["kinds"]) == (["Jupiter"], ["station"])
    server["api"].western_synastry(TwoChartsRequest(**PEOPLE, max_orb=2, compact=True))
    assert server["body"]["max_orb"] == 2


@pytest.mark.parametrize("name", ["western_synastry", "western_composite"])
def test_code_written_for_earlier_versions_still_works(server, name):
    """Up to 0.24.0 both took TwoPersonRequest, by position or by name."""
    people = TwoPersonRequest(person1=WesternBirthInput(**BIRTH), person2=WesternBirthInput(**BIRTH))
    method = getattr(server["api"], name + "_with_http_info")
    full = {"western_synastry": SYNASTRY}.get(name)
    if full is None:  # composite: only the request matters here
        raw = getattr(server["api"], name + "_without_preload_content")
        raw(people).read(), raw(two_person_request=people).read()
    else:
        server["answer"] = full
        assert method(people).data == method(two_person_request=people).data
    assert server["body"]["person1"]["date"] == "1985-11-12"
    assert "compact" not in server["body"]
