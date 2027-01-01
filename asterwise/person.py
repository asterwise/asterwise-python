"""The two ways to give a person in a matching request (hand-written, used by the generated requests).

Birth details (``BirthInput``) or, when the birth time is not known, a nakshatra
and pada (``NakshatraPersonInput``). Objects and plain dicts are both accepted.
Birth details are used when both are given, as in the API, and an error names
only the fields of the way that was used.
"""

from typing import Any, Union

from pydantic import Discriminator, Tag
from typing_extensions import Annotated

from asterwise.models.birth_input import BirthInput
from asterwise.models.nakshatra_person_input import NakshatraPersonInput


def _way(person: Any) -> str:
    if isinstance(person, NakshatraPersonInput):
        return "NakshatraPersonInput"
    if isinstance(person, dict):
        has_date = person.get("date") is not None or person.get("var_date") is not None
        if not has_date and ("nakshatra" in person or "nakshatra_pada" in person):
            return "NakshatraPersonInput"
    return "BirthInput"


EitherPerson = Annotated[
    Union[
        Annotated[BirthInput, Tag("BirthInput")],
        Annotated[NakshatraPersonInput, Tag("NakshatraPersonInput")],
    ],
    Discriminator(_way),
]


def person_from_dict(person: Any) -> Any:
    """The person inside ``from_dict``: a dict becomes the object it describes, an object stays."""
    if not isinstance(person, dict):
        return person
    return (NakshatraPersonInput if _way(person) == "NakshatraPersonInput" else BirthInput).from_dict(person)
