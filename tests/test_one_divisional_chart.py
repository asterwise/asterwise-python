"""Asked for one chart_type, the API answers with that chart and null for the other fifteen."""

from asterwise.models.divisional_response import DivisionalResponse

CHARTS = ["D1", "D2", "D3", "D4", "D7", "D9", "D10", "D12", "D16", "D20", "D24", "D27", "D30", "D40", "D45", "D60"]


def test_one_chart_is_read():
    answer = DivisionalResponse.from_dict({c: {"planets": []} if c == "D9" else None for c in CHARTS})
    assert answer.d9 == {"planets": []}
    assert answer.d1 is None and answer.d60 is None


def test_all_charts_are_read():
    answer = DivisionalResponse.from_dict({c: {"planets": [c]} for c in CHARTS})
    assert answer.to_dict()["D60"] == {"planets": ["D60"]}
