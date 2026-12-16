"""Fields the API removes on 2026-12-21 must be optional, so responses
without them still parse (breakdown, max_per_koota, origins)."""

import pytest

from asterwise.models.crystal_entry import CrystalEntry
from asterwise.models.dashakoot_response import DashakootResponse
from asterwise.models.matchmaking_response import MatchmakingResponse
from asterwise.models.natal_crystal_entry import NatalCrystalEntry
from asterwise.models.porutham_response import PoruthamResponse
from asterwise.models.thirumana_porutham_response import ThirumanaPoruthamResponse

LEGACY = {
    MatchmakingResponse: ["breakdown"],
    DashakootResponse: ["breakdown", "max_per_koota"],
    PoruthamResponse: ["breakdown"],
    ThirumanaPoruthamResponse: ["breakdown"],
    CrystalEntry: ["origins"],
    NatalCrystalEntry: ["origins"],
}


@pytest.mark.parametrize("model,fields", LEGACY.items(), ids=lambda x: getattr(x, "__name__", ""))
def test_legacy_fields_are_optional(model, fields):
    for name in fields:
        assert name in model.model_fields, f"{model.__name__}.{name} missing"
        assert not model.model_fields[name].is_required(), f"{model.__name__}.{name} is required"
