"""A matching request takes each person as birth details or as a nakshatra and pada.

The generator would wrap that choice in a class of its own and refuse the
BirthInput objects every existing program sends, so scripts/generate.sh makes
it a choice of the two classes (asterwise/person.py). These tests keep both ways working.
"""

import pytest
from pydantic import ValidationError

from asterwise.models.birth_input import BirthInput
from asterwise.models.dashakoot_request import DashakootRequest
from asterwise.models.matchmaking_request import MatchmakingRequest
from asterwise.models.nakshatra_person_input import NakshatraPersonInput
from asterwise.models.portutham_request import PortuthamRequest
from asterwise.models.thirumana_porutham_request import ThirumanaPoruthamRequest

REQUESTS = [MatchmakingRequest, DashakootRequest, PortuthamRequest, ThirumanaPoruthamRequest]
BIRTH = {"date": "1985-11-12", "time": "06:45", "location": "Mumbai"}
NAKSHATRA = {"nakshatra": "ashwini", "nakshatra_pada": 2}


@pytest.fixture(params=REQUESTS, ids=lambda r: r.__name__)
def request_class(request):
    return request.param


def test_birth_details_work_as_before(request_class):
    people = request_class(person1=BirthInput(**BIRTH), person2=BirthInput(**BIRTH))
    assert people.person1.time == "06:45"
    assert people.to_dict()["person2"]["date"] == "1985-11-12"


def test_nakshatra_and_pada(request_class):
    people = request_class(person1=NakshatraPersonInput(**NAKSHATRA), person2=NakshatraPersonInput(nakshatra=2, nakshatra_pada=3))
    sent = people.to_dict()
    assert sent["person1"] == {"name": "Chart", **NAKSHATRA}
    assert sent["person2"]["nakshatra"] == 2


def test_the_two_ways_mix_in_one_request(request_class):
    for build in (request_class.from_dict, lambda d: request_class(**d)):
        people = build({"person1": BIRTH, "person2": NAKSHATRA})
        assert isinstance(people.person1, BirthInput)
        assert isinstance(people.person2, NakshatraPersonInput)
        assert request_class.from_json(people.to_json()) == people


def test_birth_details_win_when_both_are_given(request_class):
    """As in the API."""
    both = {**BIRTH, **NAKSHATRA}
    assert isinstance(request_class.from_dict({"person1": both, "person2": both}).person1, BirthInput)
    assert isinstance(request_class(person1=both, person2=both).person2, BirthInput)


def test_a_pada_outside_1_to_4_is_refused():
    with pytest.raises(ValidationError):
        NakshatraPersonInput(nakshatra="ashwini", nakshatra_pada=5)


def test_objects_inside_a_dict_work(request_class):
    people = request_class.from_dict({"person1": BirthInput(**BIRTH), "person2": NakshatraPersonInput(**NAKSHATRA)})
    assert isinstance(people.person1, BirthInput)
    assert isinstance(people.person2, NakshatraPersonInput)


@pytest.mark.parametrize("wrong", [{"latitude": "19.07", "longitude": "72.87"}, {"latitude": 95, "longitude": 72.87}, {"ayanamsa": "x"}])
def test_birth_details_with_a_fault_are_never_sent_as_a_nakshatra(request_class, wrong):
    person = {"date": "1985-11-12", "time": "06:45", "timezone": "Asia/Kolkata", **wrong, **NAKSHATRA}
    try:
        people = request_class(person1=person, person2=person)
    except ValidationError as error:
        assert "NakshatraPersonInput" not in str(error)
    else:
        assert isinstance(people.person1, BirthInput) and "nakshatra" not in people.to_dict()["person1"]


@pytest.mark.parametrize("person", [{"dob": "1985-11-12"}, {}])
def test_an_error_names_the_field_that_is_missing(request_class, person):
    for build in (request_class.from_dict, lambda d: request_class(**d)):
        with pytest.raises(ValidationError) as error:
            build({"person1": person, "person2": BIRTH})
        assert "date" in str(error.value) and "nakshatra" not in str(error.value)


def test_a_nakshatra_without_its_pada_names_the_pada(request_class):
    with pytest.raises(ValidationError) as error:
        request_class.from_dict({"person1": {"nakshatra": "rohini"}, "person2": BIRTH})
    assert "nakshatra_pada" in str(error.value) and "date" not in str(error.value)


def test_a_person_can_be_changed_later(request_class):
    people = request_class(person1=BirthInput(**BIRTH), person2=BirthInput(**BIRTH))
    people.person1 = NakshatraPersonInput(**NAKSHATRA)
    people.person2 = NAKSHATRA
    assert people.to_dict()["person1"] == people.to_dict()["person2"] == {"name": "Chart", **NAKSHATRA}
