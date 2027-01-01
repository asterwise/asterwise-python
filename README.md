<p align="center">
  <img src="https://asterwise.com/public/logo.svg" alt="Asterwise" width="120" />
</p>

# asterwise-python

[![PyPI version](https://img.shields.io/pypi/v/asterwise)](https://pypi.org/project/asterwise/)
[![Python versions](https://img.shields.io/pypi/pyversions/asterwise)](https://pypi.org/project/asterwise/)

The official Python library for **[Asterwise](https://asterwise.com)** — Vedic + Western astrology, numerology, tarot, crystals, and dreams. 132 endpoints, generated from the API's OpenAPI document so the types match what the server sends. Every position is [checked against NASA JPL Horizons](https://asterwise.com/accuracy/), median 0.050 arcseconds over 80 positions from 1950 to 2050. Compared row by row with seven other astrology APIs, every claim sourced, at [asterwise.com/compare](https://asterwise.com/compare/).

[Documentation](https://docs.asterwise.com) · [API Reference](https://docs.asterwise.com) · [Pricing](https://asterwise.com/pricing/) · [MCP server](https://asterwise.com/mcp/) · [Postman collection](https://documenter.getpostman.com/view/58005543/2sBYAvwr1u)

## Installation

```bash
pip install asterwise
```

## Quickstart

```python
import asterwise
from asterwise.api.astrology_api import AstrologyApi

configuration = asterwise.Configuration(
    host="https://api.asterwise.com",
    access_token="YOUR_API_KEY",
)

with asterwise.ApiClient(configuration) as client:
    api = AstrologyApi(client)
    result = api.natal_chart(
        asterwise.NatalRequest(
            date="1985-11-12",
            time="06:45",
            location="Mumbai, India",
            ayanamsa="lahiri",
        )
    )
    print(result)
```

Get a free API key at [asterwise.com](https://asterwise.com).

## What you can build

| Domain | Endpoints |
|--------|------------|
| Vedic astrology | 44 |
| Matchmaking | 5 |
| Western astrology | 27 |
| Horoscope | 8 |
| Numerology | 23 |
| KP + Lal Kitab | 6 |
| Tarot | 9 |
| Crystals & dreams | 8 |
| Utilities | 2 |

*146 typed SDK methods across 15 API classes covering **132 REST endpoints** (5 endpoints keep a deprecated GET method next to the POST one; 9 endpoints also answer on GET with the same fields as query parameters).*

*Plus `UsageApi.get_my_usage` for your account's usage ([Check your usage](#check-your-usage)); it reads your account, so it is not counted as an endpoint.*

## What makes Asterwise different

- **Classical interpretation text** alongside the calculations on chart endpoints (natal chart, dasha, yogas, doshas)
- **5-level Vimshottari Dasha** (Maha → Antar → Pratyantar → Sookshma → Prana) — most APIs return two
- **Rajju and Vedha beside the score** in matchmaking, with the classical sign-lord exception applied, never folded into the points
- **HMAC-signed responses** for auditability
- **Panchanga as printed panchangs show it**: every tithi, nakshatra, yoga and karana of the day with start and end times, the festival and vrat calendar, and muhurta search with exact ISO times
- **Typed responses**: every method returns a model generated from the OpenAPI document (`.to_dict()` gives a plain dict); the `.data` of a [short answer](#short-answers-for-ai-and-voice-apps) is already one
- **MCP server** with **120 tools** for Claude and Cursor integration

## Examples

```python
from datetime import date
from asterwise.api.western_astrology_api import WesternAstrologyApi
from asterwise.api.numerology_api import NumerologyApi
from asterwise.api.tarot_api import TarotApi

with asterwise.ApiClient(configuration) as client:
    western = WesternAstrologyApi(client)
    chart = western.western_natal_chart(
        asterwise.WesternNatalRequest(
            date="1985-11-12",
            time="06:45",
            location="Mumbai, India",
        )
    )

    numerology = NumerologyApi(client)
    path = numerology.life_path_post(asterwise.LifePathRequest(date=date(1985, 11, 12)))

    tarot = TarotApi(client)
    spread = tarot.tarot_three_card(
        asterwise.SpreadRequest(question="What should I focus on this month?")
    )
```

## Short answers for AI and voice apps

AI models charge for every character they read. Set `compact=True` on a Western
astrology request and the answer keeps every fact and every row, but says each
thing once.

```python
import json
from asterwise import WesternAstrologyApi, WesternEventsRequest

with asterwise.ApiClient(configuration) as client:
    month = WesternAstrologyApi(client).western_events(
        WesternEventsRequest(
            date="1985-11-12",
            time="06:45",
            location="Mumbai, India",
            from_date="2027-01-01",
            days=31,
            planets=["Jupiter", "Saturn"],
            kinds=["aspect_exact", "station"],
            compact=True,
        )
    )
    for_your_model = json.dumps(month.data, ensure_ascii=False)
```

- With `compact=True` you get a `CompactAnswer`. Its `data` is a plain dict, exactly as the API sent it.
- Without it you get the full, typed answer.
- `planets`, `kinds` and `max_orb` ask for fewer rows. They work with both.
- The methods keep the full answer as their return type. If you use a type checker, write `cast(CompactAnswer, ...)` around a short one.

[Which calls have it and how to read a short answer](https://docs.asterwise.com/reference/compact-answers/)

## Check your usage

```python
from asterwise import UsageApi

with asterwise.ApiClient(configuration) as client:
    usage = UsageApi(client).get_my_usage().data
    print(usage.calls_used, usage.calls_limit, usage.burst_limit, usage.reset_date)
```

This call is not billed and does not use your plan's limits.

## Requirements

Python 3.10+. An API key from [asterwise.com](https://asterwise.com).

## Documentation

Full API reference: [docs.asterwise.com](https://docs.asterwise.com)

## Development

Regenerate from `https://api.asterwise.com/openapi-sdk.json` (see `asterwise-api/_docs/SDK_CONTRACT.md`).

**Requirements:** Node.js/npm (for `npx`), **Java 11+** for OpenAPI Generator.

```bash
bash scripts/generate.sh
```

**Releasing:** bump `version` in `pyproject.toml` (the only place it is set) → `bash scripts/generate.sh` (writes that version into `__version__` and the User-Agent) → update `CHANGELOG.md` → `pytest` → commit → push a `python-v<version>` tag. The publish workflow checks the tag against `pyproject.toml`, runs the tests, builds, runs `twine check` and uploads to PyPI.

## Support

support@asterwise.com

## License

MIT. See [LICENSE](LICENSE).
