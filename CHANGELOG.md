# CHANGELOG

## 0.25.0 — 2027-01-02

Generated from the API as deployed on 2027-01-02. Everything new is
optional, so existing code keeps working.

### Added

- **Short answers for AI and voice apps.** `compact` on 13 Western calls:
  events, daily, weekly and monthly transits, natal chart, solar, lunar and
  planetary returns, synastry, composite, secondary progressions, solar arc
  and eclipses. With `compact=True` the answer is the new `CompactAnswer`,
  whose `data` is a plain dict with the same facts, each said once. See
  [Compact answers](https://docs.asterwise.com/reference/compact-answers/).
- **Fewer rows.** `planets` on events and transits, `kinds` on events, and
  `max_orb` (in degrees) on charts, returns, synastry, composite, transits
  and eclipses. They work with full and short answers.
- `TwoChartsRequest` for `western_synastry` and `western_composite`, with
  `compact` and `max_orb`.

### Changed

- `western_synastry` and `western_composite` take `TwoChartsRequest` or
  `TwoPersonRequest`. The name of the argument is still
  `two_person_request`.
- Field descriptions follow the texts of the API.

## 0.24.0 — 2027-01-01

Generated from the API as deployed on 2027-01-01. Everything new is
optional, so existing code keeps working.

### Added

- **Kundli matching without a birth time.** `MatchmakingRequest`,
  `DashakootRequest`, `PortuthamRequest` and `ThirumanaPoruthamRequest` take
  each person as `BirthInput` or as the new `NakshatraPersonInput`, which has
  `nakshatra` (id, name or number) and `nakshatra_pada`. The two can be mixed
  in one request.
  `MatchmakingResponse` has `total_score_max`, sent when the exact degree of
  the Moon can add points.
- **Planet details in the birth chart.** `PlanetPosition` has
  `degree_in_sign`, `sign_lord`, `nakshatra_lord` and `speed`.
  `NatalResponse` has the same details for the ascendant (`ascendant_*`) and
  `interpretation_note`.
- **Dasha readings.** `DashaPeriod` has `outlook` and `outlook_label`.
- **Transit readings.** `GocharTransitEntry` has `transit_outlook`,
  `helped_by`, `held_back_by`, `sign_until` and `sign_returns_on`.
  `GocharSummary` has `overview`.
- **The place a chart used.** Answers have `places_used`, with the new
  models `PlaceUsed` and `OtherPlace`. It is filled when the request names a
  place in `location`.

### Changed

- Field descriptions follow the texts of the API.
- `person1` and `person2` of the four matching requests are typed as
  `BirthInput` or `NakshatraPersonInput`, so a type checker can ask which one
  it is before you read a field. The charts of `DivisionalResponse` are typed
  as optional for the same reason.

### Fixed

- `divisional_charts` with one `chart_type` returns that chart. The other fields
  of `DivisionalResponse` are then `None`.

## 0.23.0 — 2026-12-19

Generated from the API as deployed on 2026-12-19. Everything new is
optional, so existing code keeps working.

### Added

- **`node_type` on every Vedic request: `"mean"` (default) or `"true"`.**
  It picks the lunar node used for Rahu and Ketu in the whole calculation.
  The SDK checks the value before the call is sent. Natal, KP, Lal Kitab,
  Varshaphal, Prashna and transit answers carry `node_type`, the node used. Western requests accept the field;
  Western answers do not use it.
- **Calendar-day lists in `CivilDay`** (Panchanga with `day="civil"`):
  `tithis`, `nakshatras`, `yogas` and `karanas`, each with its own start and
  end, covering local midnight to midnight. New models: `CivilDayTithi`,
  `CivilDayNakshatra`, `CivilDayYoga`, `CivilDayKarana`.

## 0.22.0 — 2026-12-19

Generated from the API as deployed on 2026-12-19.

A minor release, not a patch: two inputs are now checked in the SDK before
the call is sent, so code that passed values outside these limits gets a
`ValidationError` from the SDK instead of an error from the API.

### Changed

- **Dates from 1800 to 2399.** This is the range the calculations cover.
  - `western_moon_calendar`: `year` must be 1800-2399 (was 1-3000).
  - `western_moon_phase` and `ayanamsha` say the same range. A date outside
    it gets a 422 validation error with a clear message.
- **Porutham and Thirumana Porutham** follow Kalaprakasika (1917). The
  method descriptions say so. See the API changelog for what changed in the
  answers.
- `geocode`: `q` can be at most 200 characters.

### Added

- `from_date` and `to_date` on `AshtottariRequest`: get only the periods
  running in a date range, as in Vimshottari.
- `attribution` on the `geocode` answer: credit for the place data.

## 0.21.0 — 2026-12-17

Generated from the API spec that ships with this release. The answers do not
change.

A minor release, not a patch: the types of these fields change (they can
now be missing), so typed code that reads them may need a check.

### Fixed

- **Answers without the old fields now parse.** These fields were required,
  so a call would fail with a `ValidationError` once the API stops sending
  them. They are optional now:
  - `breakdown` on `matchmaking`, `matchmaking_dashakoot`,
    `matchmaking_porutham` and `matchmaking_thirumana_porutham`, and
    `max_per_koota` on `matchmaking_dashakoot`. Use `kootas`, `poruthams`
    and `koota_max`.
  - `origins` on every crystal answer (`crystal`, `crystals_list`,
    `crystals_by_planet`, `crystals_recommend`, `crystals_recommend_natal`).
    It has no replacement.
  - `plane` on each Lo Shu number (`lo_shu`). It is still sent.
- The old fields now stay until **2027-02-01** (was 2026-12-21). Every
  earlier SDK version fails on these calls once they are gone, so upgrade
  before then: `pip install -U asterwise`.

## 0.20.0 — 2026-12-09

Generated from the API as deployed on 2026-12-09.

### Added

- **`dream_interpret`** (`POST /v1/dreams/interpret`): send a dream as the
  dreamer tells it, in English (up to 5,000 characters), and get back every
  dream symbol it names, in the order it names them, with the situations
  whose words the text also uses and the full symbol. Optional
  `max_symbols` (1-25, default 10). The same text always gives the same
  answer.
- **`dream_symbols`, new filters**: `q` (search names and aliases),
  `archetype`, `tone`, `letter`, and paging with `limit` and `offset`.
  `category` stays the first argument.
- **Dream symbols, new fields**: `aliases`, `traditional_meaning` and
  `vedic_in_texts` on each symbol; `matched`, `offset`, `next_offset` and
  `query` on the list answer. `traditions_agree` can now also be
  `not_comparable`.
- **Crystals, new field**: `health_note` on each crystal (also in the natal
  crystal recommendations): one line saying the healing texts are given as
  per traditional belief.

No field was removed or renamed.

## 0.19.0 — 2026-12-06

Generated from the API as deployed on 2026-12-06.

### Added

- **Lal Kitab chart, new fields** (from the 1952 Lal Kitab): `alone_effect`
  and `reference` on each planet, `reference` on each house,
  `verse_effects`, `combination_items`, `house_1_strength`, and
  `chart_types.notes`.
- **Lal Kitab remedies, new fields**: on each remedy `quick_remedy`,
  `protection`, `malefic_signs`, `helpful`, `helper_remedy` and `helped_by`;
  `malefic_signs` on `not_remediable`; and `remedy_period`, `remedy_rules`
  and `marriage_remedies` on the answer.
- **Lal Kitab annual chart**: `grace_days`.

No field was removed or renamed.

## 0.18.0 — 2026-12-05

Generated from the API as deployed on 2026-12-05.

### Added

- **`lal_kitab_annual_chart`** (`POST /v1/astro/lal-kitab/annual-chart`):
  the Lal Kitab annual chart (varshphal) for one year of life, 1-120, from
  the 1952 Lal Kitab table, with the month each planet acts in, the planet
  of deceit for the year and the 35-year cycle ruler.
- **Lal Kitab chart, new fields** (all from the 1952 Lal Kitab): friends,
  equals and enemies; aspects; sleeping and kayam (firm) state; house lords
  of blank houses, fate-awakening planet and ages; artificial planets,
  eclipses, special effects, confrontations; chart types (blind, adult,
  minor, pious); the Moon chart; and the debt (rin) conditions.

No field was removed or renamed.

## 0.17.1 — 2026-12-04

Generated from the API as deployed on 2026-12-04.

### Changed

- Descriptions only: the natal chart, Western natal chart, eclipses and
  reference charts methods no longer name an ephemeris (Asterwise now
  calculates with its own engine, built on NASA JPL DE440). No code,
  field or type changed.

## 0.17.0 — 2026-12-02

Generated from the API as deployed on 2026-12-02.

### Added

- **42 more name labels.** Values that are themselves names now carry a
  label beside them too, in the same way as 0.16.0: for example
  `nature_label`, `dignity_label`, `paksha_label`, `element_label`,
  `verdict_label`, `phase_label`, `suit_label`, `yes_no_label` and
  `sade_sati_phase_label`. Like the other labels they are only sent when an
  answer is in a language other than English, so every public answer leaves
  them empty (`None`) for now.

### Changed

- Field description: "Makar Sankranti" (was "Makara Sankranti"), the one
  spelling used everywhere.

No fields were removed or renamed.

## 0.16.0 — 2026-11-26

Generated from the API as deployed on 2026-11-26.

### Added

- **A fixed id beside every name.** Every name in an answer (planet, sign,
  nakshatra, house lord, yoga, dosha, koota, tarot card, crystal and the
  rest) now has a typed id next to it: `sign` with `sign_id`, `planets` with
  `planet_ids`, a record's `name` with `id`. Ids are lower case and never
  translated, so match on them instead of the display name.
  The full list is on the Names and IDs page: https://docs.asterwise.com/reference/names-and-ids/
- **Name labels, ready for other languages.** Each name can also carry its
  name in the answer's language: `<field>_label` (or `<field>_labels` for a
  list), `label` on a named record (`name_label` when the record already has
  a `label`), `label_text` for a field that is itself called `label`,
  `yoga_label`, `type_labels` on doshas and `compatibility_level_label`. The
  response envelope gains `key_labels` for maps keyed by names or ids. These
  fields are only sent when an answer is in a language other than English.
  Every answer is English today, so they stay empty (`None`) for now.
- Ashtottari Dasha: `niyama` reports both classical conditions
  (`rahu_condition`, BPHS 46.17, the one applied; `paksha_condition`,
  BPHS 46.23, reported only). New models `AshtottariNiyama` and
  `AshtottariNotApplicableResponse`.
- Western events: lunation events carry `title_id` (for example `full_moon`).
- Matchmaking: `kootas` (Ashtakoota, Dashakoot) and `poruthams` (Porutham,
  Thirumana Porutham), each koota or porutham under its id, with `koota_max`
  on Dashakoot. They replace `breakdown` and `max_per_koota`, which stay
  until 2026-12-21.

### Changed

- `ashtottari_dasha` now returns either the dasha periods or the
  not-applicable answer (`applicable: false` with `reason`), matching what
  the API sends. Before, a chart where Ashtottari does not apply could not
  be read into the typed model.
- Crystals: `origins` is deprecated and will be removed on 2026-12-21.
- Method help texts follow the current API descriptions.
- The generated holder classes for answers with two shapes (`Data`,
  `Data1` and so on) are numbered again, because Ashtottari became one of
  them. Import the named models (for example `BiorhythmRangeResponse`)
  instead of the numbered holders.

## 0.15.0 — 2026-11-04

Generated from the API as deployed on 2026-11-04.

### Added

- `WesternAstrologyApi.western_chart`: `POST /v1/western/chart` draws a
  Western (tropical) natal chart wheel and returns it as an SVG string
  (`WesternChartResponse.svg`). It shows the signs, house cusps and the
  AC/DC and MC/IC axes, the 10 planets, the lunar nodes, Chiron and Black
  Moon Lilith, and aspect lines, with the same positions, cusps and aspects
  as `western_natal_chart`. Options: `theme` (light or dark), `colors`,
  `transparent`, `glyphs` (symbols or letters), `show_degrees`,
  `show_aspects`, `minor_aspects`, `show_points`, `node` (true or mean),
  `show_details`. Without a birth time the wheel has no houses.
- New models `WesternChartRequest`, `WesternChartColors`,
  `WesternChartResponse`, `ApiResponseWesternChartResponse`.

## 0.14.0 — 2026-11-04

Generated from the API as deployed on 2026-11-04.

### Added

- `DashaRequest` takes optional `from_date` and `to_date` (YYYY-MM-DD, UTC).
  The dasha answer then holds only the periods running in that range, at
  every level, so a five-level timeline for one year is about 110 KB instead
  of over 20 MB. `interpretation` still describes today's periods.
- With both dates set no more than 10 years apart, a `levels` 4 or 5 request
  counts as 1 call toward the per-minute limit instead of 3 or 10.

## 0.13.2 — 2026-11-03

Generated from the API as deployed on 2026-11-03. No methods or models
changed.

### Changed

- `chart_svg` help text matches the API: North Indian charts number each house
  with its sign (Mesha = 1), South Indian charts show house numbers counted
  from the Lagna, and East Indian charts show sign names only.
- The API now spells Scorpio "Vrishchika" in every Vedic answer, including
  ashtakavarga sign keys. If your code matches the older "Vrischika",
  update it; the API still accepts both spellings as input.

## 0.13.1 — 2026-10-29

Generated from the API as deployed on 2026-10-29. No methods or models
changed.

### Changed

- `chart_svg` help text matches the API: it lists the `vargas` field and the
  ↑ (exalted) and ↓ (debilitated) marks in the legend.
- API keys work once the account's email is confirmed. Until then calls
  return 403 `email_not_verified` (already one of the SDK's error codes);
  confirm the email and the same key works.

### Development

- `filelock` 4.2.1 or newer in the development tools on Python 3.11 and
  newer (it comes in with tox; 4.2.1 doesn't support 3.10). It isn't part of
  the installed package.

## 0.13.0 — 2026-10-28

Generated from the API as deployed on 2026-10-28 (chart drawings and
Western points). Nothing removed: every method and model from 0.12.2 is
still here.

### Added

- Chart pictures: `chart_svg` takes `vargas` (any of D1, D2, D3, D4, D7, D9,
  D10, D12, D16, D20, D24, D27, D30, D40, D45, D60) and `styles` (north,
  south, east) and returns those divisional charts in `vargas`
  (`VargaChartSVGs`). New drawing options: `show_degrees`, `theme` (light/dark),
  `colors` (`ChartColors`, hex), `transparent` and `show_details`.
- Western points: `western_natal_chart` returns `points` (`WesternPoint`): mean and
  true North and South Node, mean Lilith (Black Moon) and Chiron. Solar,
  lunar and planetary returns include them in their chart too.
- Daily factors (Vedic and Western) take `target_time` (HH:MM, 12:00 by
  default): the moment of the day the sky is read. Panchanga calendar days
  include `moon_rashi`, the Moon's sign spans for the day.
- `UsageApi(client).get_my_usage()` (returns `ApiResponseMyUsageResponse`): this month's calls used, monthly limit, per-minute limit and
  reset date for your account (`GET /v1/keys/me/usage`). Not billed; 60 calls
  a minute per key. Written by hand, since the generated spec leaves out the
  account routes.
- Fields the API already sends, now typed: `vela` on Choghadiya periods,
  `needs_birth_time` on dosha and yoga results, `imbalance` on Papa Samyam,
  `verse` on Pitru Dosha combinations, `indicators` and `source` on Pitru
  Dosha, and `minimum_poruthams_met` on Porutham.

### Changed

- Western synastry, composite and compatibility requests type each person as
  `WesternBirthInput`. It has the same fields as `BirthInput`; the
  description says the tropical zodiac is always used. In Python, pass a dict or a
  `WesternBirthInput`; a `BirthInput` object is rejected by validation
  (`BirthInput(...).to_dict()` converts one).
- The classic chart pictures have a refreshed look: left-aligned title,
  Cancer shown as "Cn", new ↑/↓ marks for exalted and debilitated grahas,
  and a slightly taller image. Positions are unchanged.
- Daily factors: `instant_utc` is the `target_time` moment (still local noon
  when `target_time` is left out).
- `target_time` is checked to be HH:MM (00:00 to 23:59) before the request is sent.
- Daily factors: a `state` row's `at_utc` is the moment its value was read;
  the value can change later that day.
- Pitru Dosha: each combination's `weight` is 1 (each one counts once).
- Endpoint and field descriptions updated to match the API.

## 0.12.2 — 2026-10-26

Description text only, matching the API as deployed on 2026-10-26. No method,
model or field changed.

### Changed

- Endpoint and model descriptions name no third-party reference software: the
  reference charts come from an independent reference implementation, and the
  matchmaking verdict is described as following the published Ashtakoota bands.

## 0.12.1 — 2026-10-16

Generated from the API as deployed on 2026-10-16. No method added, removed
or renamed.

### Changed

- `panchanga_calendar_post` accepts `location` (a city name) as the GET form already
  did; `lat` and `lon` are optional when `location` is given.
- Every request field and query parameter now has a description in the
  docstrings (42 had none).
- The two GET forms of the monthly panchanga calendar and business-name
  numerology are GET twins of their POST forms, like the place-and-date
  GETs: same answer, same fields. The API therefore counts 129 endpoints,
  not 131; every method is still here.
- README: the "What you can build" table counts endpoints and adds up to
  129; package description says 129 endpoints.

## 0.12.0 — 2026-10-12

Generated from the API as deployed on 2026-10-12. Ten new endpoints and
additive upgrades across the Vedic and Western tracks; nothing removed or
renamed. GET twins of the place-and-date endpoints are included as
`*_get` methods.

### Added

- `tarabala` — Tarabala and Chandrabala over 1 to 31 days with the Moon's
  star and sign change times.
- `vedic_daily_factors` / `western_daily_factors` — every classical factor
  for a person on a day in one shape: raw value and range, frame, verdict
  by its own rule, rule source, signification ids, time. No weighting.
- `vedic_events` / `western_events` — one timeline for 1 to 31 days:
  ingresses, stations, Moon changes, natal contacts, eclipses, dasha or
  profection changes, each with its exact time.
- `western_horary` — the chart of a question moment with Lilly's rules named.
- `western_day` — planetary hours, void-of-course Moon and Moon sign changes
  for one calendar day at a place.
- `vedic_significations` / `western_significations` — BPHS and Lilly house
  and planet significations with stable ids.
- `reference_charts` — published test charts with independent reference
  values.
- `panchanga_get`, `panchanga_hora_get`, `panchanga_rahu_kaal_get`,
  `panchanga_choghadiya_get`, `western_planetary_hours_get`,
  `western_void_of_course_get`, `western_day_get` — cacheable GET twins.
- Panchanga windows (hora, rahu kaal, choghadiya, Tamil, panchanga timings):
  `*_at` (ISO local with date and offset) and `*_utc` beside every HH:MM
  field; 'status` = `no_sunrise` at polar latitudes instead of an error;
  panchanga `day=civil` adds `civil_day`; timings include `horas` and a
  `nature` tag per window.
- `birth_time_provided` on every personal response; natal and gochar carry
  `tropical_sign` labels; Western transits take 'snapshot_time` and
  'snapshot_timezone` and report 'snapshot_utc`.
- Every response carries the `X-Calc-Version` header (engine build).

## 0.11.0 — 2026-10-11

Generated from the API as deployed on 2026-10-11. Four new Western endpoints
and three additive upgrades; nothing removed or renamed.

### Added

- `western_void_of_course` — void-of-course Moon periods in a date range
  (traditional rule: last exact Ptolemaic aspect to Sun–Saturn before the
  Moon leaves its sign, Lilly 1647).
- `western_planetary_hours` — the 24 planetary hours for a date and place
  with local and UTC times.
- `western_profections` — annual profections: profected whole-sign house,
  sign and lord of the year, plus the next twelve years. Birth time required.
- `western_eclipses` — solar and lunar eclipses in a range (up to 10 years)
  with natal planets and angles within 3° of the eclipse degree.
- Western transits (daily/weekly/monthly): `exact_at` and `days_to_exact` on
  every transit aspect; `natal_house` on every transiting planet; request
  `house_system`; response `house_system` and `birth_time_provided`.
- `/v1/astro/transits`: request `ayanamsa` (`lahiri` default, `raman`, `kp`,
  `tropical`); response `zodiac` and `ayanamsa`; sign names and zodiac on
  every ingress and station event.
- Gochar (`/v1/astro/gochar`): `favorable_reason` on each transit row;
  `quality`, `interpretation` and `themes` now always agree with
  `is_favorable_from_moon` (bindu override included) and carry descriptions.

### Changed

- Compatibility person `name` description: required, but only the birth
  date changes the score.

## 0.10.0 — 2026-10-08

Generated from the API as deployed on 2026-10-08, after a full accuracy pass
of the calculation engines against classical texts and reference software.
Requests are unchanged apart from the new optional inputs below; most
changes are new response fields and corrected values.

### Added

- Western natal and solar return charts: `WesternPlanetPosition.essential_dignities`
  (William Lilly's full scoring: domicile, exaltation, triplicity, term, face,
  detriment, fall, peregrine and a total) and `WesternNatalResponse.sect`
  (`day` or `night`).
- Dashas: `dasha_start_date` and `balance_years` on the first Vimshottari,
  Yogini and Ashtottari period.
- KP: `KPChartResponse.house_basis` and per-planet `rasi_house`;
  `KPHouseSignificators.strength_order` (strongest first);
  `KPRulingPlanetsResponse.target_timezone` and `local_time_status`.
- Pitra dosha: `combinations_detail` (`PitruCombination`: name, description,
  factors, weight).
- Gochar: `ashtakavarga_score_reduced` and `bindu_override`.
- Varshaphal: `vara_lord` (the weekday lord, which `year_lord` has always
  returned).
- Sade Sati: `segments` and `is_interrupted` on each phase, period and small
  panoti, so retrograde re-entries show up (`SadeSatiPeriod`,
  `SadeSatiPhase`, `SaturnStay`).
- Moon phase: `next_phase_at`, `computed_at`, `principal_phase`,
  `principal_phase_at` (exact phase instants).
- Transits: `datetime_utc` on ingress and station events.
- Festivals: `tithi_at_moonrise` for moonrise rules such as Karva Chauth.
- Biorhythm: `trend` (rising, falling or turning).
- Western composite, progressed and solar arc planets: `dignity_disputed`;
  composite aspects add `planet_a` / `planet_b` (`CompositeAspectSchema`).
- Numerology: mobile and vehicle numbers return `master_number`,
  `digits_used` and `country_code`; `MobileNumberRequest.country` (optional
  ISO country the number is dialled in); name correction returns
  `expression_karmic_debt`, `soul_urge_karmic_debt` and
  `personality_karmic_debt`; Lo Shu numbers add `lo_shu_plane`.
- Rudraksha: `how_to_wear`.
- Optional `timezone` for tarot card of the day, and `date` / `timezone`
  for angel number of the day.

### Changed

- Typed models replace plain dicts in four places: `KPChartResponse.planets`
  (`KPPlanet`), `KPSignificatorsResponse.significators`
  (`KPHouseSignificators`), `SadeSatiResponse.all_periods` (`SadeSatiPeriod`)
  and `CompositeResponse.aspects` (`CompositeAspectSchema`). Read them as
  attributes (`planet.house`) or call `.to_dict()` for the old shape.

### Values now match the classical sources

- Dashas: Vimshottari sub-periods at birth, Yogini over three full cycles,
  Ashtottari nakshatra groups and applicability, Char Dasha by K.N. Rao's
  own rules.
- KP: planet houses are cusp to cusp; ruling planets default to the current
  moment in the place's own time zone.
- Divisional charts and strength: D30 and D60 tables, Vimshopaka and
  Shadbala (checked against B.V. Raman's worked example).
- Yogas, doshas and gochar: full graha drishti, whole-sign house lords,
  vedha pairs; Mangal dosha is cancelled only by a Jupiter or Venus that is
  not debilitated or combust.
- Varshaphal: the solar return nearest the birthday, Muntha, Tri-Rashi lord,
  Ithasala, Sahams and Harsha Bala.
- Festivals, moon phases and Sade Sati dates; gems and crystals follow one
  functional benefic rule (54 crystals).
- Western: hemisphere counts, applying aspects, progressed Ascendant and
  sign compatibility scores.
- Numerology: names are reduced part by part with karmic debt found
  anywhere in the reduction; Y is always a consonant; mobile numbers leave
  the country code out; Lo Shu planes follow the Lo Shu square; lucky
  numbers are 1-9 plus your core numbers.

## 0.9.1 — 2026-10-08

### Changed

- `LalKitabRequest.ayanamsa` accepts `lahiri` (default), `raman` and `kp`,
  and the API now uses the one sent (it used Lahiri for every value before).
  `tropical` is refused: Lal Kitab starts from the sidereal Indian chart.

## 0.9.0 — 2026-10-08

Generated from the API as deployed on 2026-10-08, where Lal Kitab now follows
the 1952 Lal Kitab: houses are counted from the lagna, and every table and
remedy cites the book.

### Changed (breaking for `lal_kitab_remedies`)

- `LalKitabPlanetRemedy` drops `kachcha_ghar` and `priority` (neither is in
  the 1952 text) and adds `effect` and `malefic_reasons`. The API no longer
  sends the old fields, so 0.8.0 and older fail to parse this response:
  upgrade to 0.9.0 to keep using `lal_kitab_remedies`.
- `LalKitabRemediesResponse.remedies` lists only planets that need a remedy,
  not all nine.

### Added

- `LalKitabRemediesResponse`: `ascendant`, `not_remediable`, `rin_remedies`,
  `rule`, `sources`, `birth_time_provided`.
- `LalKitabRemedyItem`: `page`, `condition`, `note`.
- `LalKitabChartResponse`: `ascendant`, `sources`, `birth_time_provided`.
- New models `LalKitabAscendant`, `LalKitabNotRemediable`, `LalKitabRinRemedy`,
  `LalKitabRinFound`.

### Fixed

- `LalKitabRequest.ayanamsa` says it is ignored (Lal Kitab always uses Lahiri).

## 0.8.0 — 2026-10-06

Generated from the API as deployed on 2026-10-06. Requests on the wire are
unchanged; the models now say what the API has always required.

### Changed (breaking for three methods)

- `pitra_dosha`, `ghat_chakra` and `crystals_recommend_natal` take their own
  request models, so the argument name changes:
  - `pitra_dosha(birth_input=BirthInput(...))` →
    `pitra_dosha(pitru_dosha_request=PitruDoshaRequest(...))`
  - `ghat_chakra(birth_input=BirthInput(...))` →
    `ghat_chakra(ghat_chakra_request=GhatChakraRequest(...))`
  - `crystals_recommend_natal(natal_request=NatalRequest(...))` →
    `crystals_recommend_natal(natal_crystal_request=NatalCrystalRequest(...))`

  The fields are the same as before except that `time` is required
  (`NatalCrystalRequest` also drops `include_interpretation`, which the
  endpoint never read). `BirthInput` and `NatalRequest` are unchanged,
  because other endpoints use them without requiring a time.
- `time` is required on the request models of the 16 endpoints that always
  rejected a request without it: `KPBirthRequest` (KP chart and
  significators), `AtmakarakaRequest`, `CharDashaRequest`,
  `IshtaDevtaRequest`, `VarshaphalRequest` (varshaphal, saham, harsha bala),
  `GocharRequest`, `DashaTransitsRequest`, `RemediesRequest`,
  `GemstoneRequest`, `NakshatraPredictionRequest`, plus the three new models
  above. Code that left it out failed at the API; now the model refuses it.

### Added

- `PrashnaRequest.ayanamsa` accepts `raman` and `tropical` as well as
  `lahiri` and `kp`.

### Fixed

- Five method descriptions no longer mention "Core tier" or "Vedic tier"
  plans, which don't exist.

## 0.7.0 — 2026-10-05

### Changed (breaking for Python 3.9)

- Python 3.10 or newer is required. Python 3.9 reached end of life in
  October 2025, and the security fixes below only exist for 3.10+. On 3.9,
  pip keeps you on 0.6.x, which keeps working.
- `urllib3` 2.8.0 or newer is required (security fixes PYSEC-2026-4175,
  -4176 and -4177; 0.6.x allowed 2.1.0).

### Added

- `ErrorCode.ACCOUNT_ACTION_LIMIT_EXCEEDED` (dashboard only: a deletion code
  asked for too often, or a data export already running).

### Fixed

- `geocode` description: "Returns up to `limit` matches (default 5, at most
  10)" instead of a raw `{limit}`.

## 0.6.0 — 2026-10-04

Regenerated from the API as deployed on 2026-10-04. Existing calls keep
working; the minor version moves because error codes were removed.

### Added

- `life_path_post`, `lucky_numbers_post`, `mobile_number_post` and
  `vehicle_number_post`, with request models `LifePathRequest`,
  `LuckyNumbersRequest`, `MobileNumberRequest` and `VehicleNumberRequest`.
  They send the birth date, name, phone or plate number in the request body
  instead of the URL, where proxy and server logs keep it. Same results as
  the old methods.
- `ErrorCode` values `session_required`, `email_not_verified` and
  `login_attempts_exceeded` (dashboard and account routes only).

### Changed

- `PersonalYearPostRequest.name` is optional; the calculation never used it.

### Deprecated

- `life_path`, `personal_year`, `lucky_numbers`, `mobile_number` and
  `vehicle_number` (the `GET` forms) now emit a `DeprecationWarning`. They
  keep working for at least 12 months; switch to the `_post` methods.

### Removed

- Eight `ErrorCode` values for magic-link sign-in, which the API removed:
  `magic_link_not_found`, `magic_link_already_used`, `magic_link_expired`,
  `magic_link_ip_limit_exceeded`, `magic_link_email_limit_exceeded`,
  `exchange_code_not_found`, `exchange_code_already_used`,
  `exchange_code_attempt_limit_exceeded`. Only the website's sign-in pages
  could receive them.

## 0.5.0 — 2026-10-04

Regenerated from the API as deployed on 2026-10-04. No method or request
field changed.

### Removed

- `ErrorCode` values `endpoint_restricted` and `invalid_key_name`. Both came
  only from the API's old unauthenticated `POST /v1/keys` route, which was
  retired; the SDK never called it. Keys are created in the dashboard.

## 0.4.0 — 2026-10-04

Regenerated from the API as deployed on 2026-10-04. No method or request
field changed. The minor version moves because five error codes were
removed, which can break code that names them.

### Removed

- Five `ErrorCode` values the API never returned:
  `date_out_of_supported_range`, `polar_latitude_unsupported`,
  `interpretation_not_found`, `insufficient_tier`, `dependency_unavailable`
  (`asterwise.models.ErrorCode` and `asterwise.types.ErrorCode`). Dates
  outside 1800-01-01 to 2099-12-31 come back as `validation_error`, as
  they already did.

### Fixed

- `CrystalsApi` natal recommendation docstring: "the Trikona Trikona
  lordship" and "lordsing" typos.

## 0.3.1 — 2026-09-28

Regenerated from the API as deployed on 2026-09-28 (engine 7d68ba3).
Additive only: no method, field or type changed.

### Added

- `utc_offset` (`±HH:MM` or `±HH:MM:SS`) on every birth-data request model
  (`NatalRequest`, `DashaRequest`, `DivisionalRequest`, the Western requests
  and the rest): an explicit offset that overrides the time zone's.
- `NatalResponse.birth_moment` (`BirthMoment`): the UTC instant the chart
  used, the offset applied, where it came from (`iana`, `local_mean_time`,
  `explicit_offset`) and whether the local time fell in a daylight-saving
  gap or overlap.
- `AyanamshaSystemValue.true_value_decimal`: mean ayanamsa plus nutation,
  the offset the API subtracts from apparent positions. `value_decimal`
  stays the mean value.

The API fixes that came with these fields (sidereal positions corrected for
nutation, full time zone history, birthplace local mean time for old dates,
and others) apply to 0.3.0 too; 0.3.0 reads the new responses, ignoring the
new fields. See https://docs.asterwise.com/reference/changelog.

## 0.3.0 — 2026-09-28

Regenerated from the API as deployed on 2026-09-28. No method was removed
and no request model lost a field.

### Changed (breaking)

- **45 methods now return typed models instead of plain dicts.** They
  previously returned `object` (the decoded JSON); they now return the
  generated `ApiResponse...` model for the endpoint, like the other 74
  methods already did. Replace `result["data"]["x"]` with `result.data.x`,
  or call `result.to_dict()` to keep dict-style code working. Affected:
  - AstrologyApi: `atmakaraka`, `ayanamsha`, `char_dasha`,
    `dasha_transits`, `gemstones`, `ghat_chakra`, `gochar`, `ishta_devata`,
    `matchmaking_dashakoot`, `matchmaking_papasamyam`,
    `matchmaking_porutham`, `matchmaking_thirumana_porutham`, `muhurta`,
    `nakshatra`, `nakshatra_prediction`, `pitra_dosha`, `planet_nature`,
    `puja_suggestions`, `remedies`, `rudraksha`, `varshaphal`,
    `varshaphal_harsha_bala`, `varshaphal_saham`
  - HoroscopeApi: `horoscope_daily`, `horoscope_weekly`,
    `horoscope_monthly`, `horoscope_yearly`
  - KpApi: `kp_chart`, `kp_ruling_planets`, `kp_significators`
  - LalKitabApi: `lal_kitab_chart`, `lal_kitab_remedies`
  - NumerologyApi: `business_name`, `business_name_post`, `chaldean`,
    `lo_shu`, `mobile_number`, `name_correction`, `vehicle_number`
  - PrashnaApi: `prashna`
  - WesternApi: `western_biorhythm`, `western_horoscope_daily`,
    `western_horoscope_weekly`, `western_horoscope_monthly`,
    `western_horoscope_yearly`

  Before release, every model was checked against real responses: 107 of
  107 endpoints parsed from responses produced by the deployed API code,
  and the eight horoscope endpoints checked against the generation schema
  their stored content is validated with.
- User-Agent is now `asterwise-python/<version>` (was
  `OpenAPI-Generator/0.2.0-dev/python`).

### Added

- Panchanga (`panchanga`, `panchanga_calendar`): the whole panchanga day:
  every tithi, nakshatra, yoga and karana with start and end times and
  kshaya/vriddhi flags; sunrise, sunset, moonrise, moonset; masa (amanta and
  purnimanta, Adhik months); samvat; ritu; ayana; and the day's timings
  (Rahu Kaal, Gulika, Yamaganda, Abhijit, Brahma Muhurta, Durmuhurta,
  Varjyam, Amrit Kaal, Bhadra, Panchaka, Pradosh).
- `panchanga_festivals`: `categories` parameter (festival, vrat, sankranti,
  eclipse, period) and per-entry `masa`, `tithi`, `rule`,
  `observance_window`, `end_date`, `sankranti` and `eclipse`.
- `muhurta`: six more activities (`vehicle_purchase`, `property_purchase`,
  `mundan`, `annaprashan`, `upanayana`, `vidyarambha`), `location`,
  `participants` (Tarabala, Chandrabala), `max_windows_per_day`,
  `min_duration_minutes`; windows add `start_at` / `end_at` (ISO 8601),
  `civil_date`, `panchanga_day`, `grade`, `reasons`, `cautions`.
- Divisional charts: `dignity`, `is_vargottama`, `house` per planet and a
  `houses` table per chart; nakshatra prediction: Tarabala `cycle_name`
  and `transit_nakshatras`.
- Typed models for 169 more response and nested types.

### Fixed

- `__version__` read `0.2.0-dev` after a regeneration; the version is now
  taken from `pyproject.toml` by `scripts/generate.sh`, and a test keeps
  `__version__`, the User-Agent and the debug report in step with it.
- `planet_nature`: `tattva` is optional (null for Rahu and Ketu); the typed
  model would otherwise reject that response.

## 0.2.4 — 2026-09-05

### Changed

- License: the SDK is now MIT licensed (LICENSE file added; metadata
  previously read "Commercial"). Use of the API itself remains governed
  by the Asterwise terms.
- Package description and keywords now state that the SDK is generated
  from the OpenAPI document, that positions are checked against NASA JPL
  Horizons (https://asterwise.com/accuracy/), and that an MCP server is
  available; README lead links the accuracy page; pricing URL fixed.
- No code changes.

## 0.2.3 — 2026-05-27

### Changed (cleanup — content provenance)

- SDK regenerated from post-F-130 asterwise-api OpenAPI.
  Generated files no longer contain BPHS chapter citations,
  Phaladeepika / Robert Hand / classical text attributions
  in route descriptions or schema documentation.
- **Wire response shape changed (pitra-dosha endpoint):**
  `bphs_combinations_triggered` renamed to
  `combinations_triggered`; `bphs_combinations_count`
  renamed to `combinations_count`. Update any Python code
  that reads these response fields.
- **Wire response shape changed:** `classical_source`,
  `classical_sources`, and `classical_note` fields removed
  from pitra-dosha, ghat-chakra, prediction, crystal, and
  sade-sati endpoint responses. Update any Python code
  that reads these fields.

### Fixed

- README no longer claims "Classical accuracy" or "Classical
  BPHS source citations" — removed promotional language per
  asterwise-api/AUTHORING_RULES.md Rule 5 and Rule 2.

## 0.2.2 — 2026-05-23

### Fixed

- **README domain table arithmetic**: previous table
  double-counted matchmaking (5 methods inside AstrologyApi
  appeared in 'Vedic astrology: 38' AND 'Matchmaking: 5') and
  Western horoscope (4 methods inside WesternApi appeared in
  'Western astrology: 21' AND 'Horoscope: 8'). Replaced with a
  verified disjoint 9-row partition summing to 117: Vedic 40,
  Matchmaking 5, Western 17, Horoscope 8, Numerology 24,
  KP+Lal Kitab 5, Tarot 9, Crystals & dreams 7, Utilities 2.

### No code changes

This is a docs-only patch release. SDK surface unchanged from
0.2.1 — same 117 typed methods. Upgrading is useful only for
the corrected PyPI landing page.

## 0.2.1 — 2026-05-23

### Docs

- Rewrote README to match world-class SDK README pattern
  (Anthropic / Stripe / OpenAI peer-grade). Domain table for the
  full 117-operation surface; 3 short examples demonstrating
  Western astrology, numerology, and tarot.
- Removed stale 'v0.1.4', '59 of 117 endpoints', and 'Coverage
  gap will close in the next SDK regeneration' language. The
  0.2.0 release closed that gap; the README now correctly
  describes the shipped surface.
- Updated framing from 'Vedic Astrology API' to 'Vedic + Western
  astrology, numerology, tarot, crystals, dreams' to match the
  post-0.2.0 product scope.

### Metadata

- pyproject.toml `description` rewritten: 'Official Python SDK
  for the Asterwise API — Vedic and Western astrology, numerology,
  tarot, crystals, dreams. 115+ endpoints.'
- pyproject.toml `keywords` expanded from 3 (default
  OpenAPI-Generator) to 13 product-relevant search terms.
- pyproject.toml URLs: replaced placeholder GIT_USER_ID/GIT_REPO_ID
  with real Homepage, Documentation, Repository, Bug Tracker,
  Changelog links.

### No code changes

This is a docs-only patch release. SDK surface unchanged from
0.2.0 — same 117 operations, same method names, fully
backward-compatible. Upgrading from 0.2.0 is a no-op for code;
the upgrade is only useful for the corrected PyPI landing page
metadata.

## 0.2.0 — 2026-05-22

### Added

- **58 new SDK operations** covering product domains absent from
  0.1.4:
  - Western astrology (21 ops): natal chart, synastry, composite,
    compatibility (with zodiac variant), solar / lunar / planetary
    returns, secondary and solar-arc progressions, daily / weekly /
    monthly transits, moon phase, moon calendar, biorhythm, aspects,
    and daily / weekly / monthly / yearly horoscope by sun sign
  - Tarot (9 ops): card_of_the_day, list cards, list major arcana,
    list cards by suit, get single card, draw, celtic-cross /
    three-card / yes-no spreads
  - Numerology Pythagorean numbers and angel numbers (10 ops):
    expression_number, soul_urge_number, personality_number,
    maturity_number, balance_number, karmic_lessons, personal_cycles,
    angel_number, angel_today, angel_personal
  - Crystals (5 ops): list_crystals, get_crystal, by_planet,
    recommend, recommend_natal
  - Astrology gap-fills (11 ops): ayanamsha, ghat_chakra,
    nakshatra_prediction, panchanga_tamil, panchanga_festivals,
    pitra_dosha, planet_nature, puja_suggestions, rudraksha,
    varshaphal_harsha_bala, varshaphal_saham
  - Dreams (2 ops): dream_symbols, dream_symbol

- **5 new API classes**: TarotApi, CrystalsApi, DreamsApi,
  WesternApi, WesternAstrologyApi.

### Fixed

- **F-35**: `asterwise.__version__` was '0.1.1' while pyproject.toml
  and PyPI shipped 0.1.4 — drift fixed; both now at 0.2.0 and
  enforced in the release process.

### Removed

- **F-40**: `asterwise/api/astrology0_api.py` removed. Orphan module
  duplicating astrology_api.py with no matching tag in the current
  SDK contract spec.
- **F-41**: `docs/ReportsApi.md` removed. Orphan documentation for
  a reports_api.py module that was deliberately removed in v0.1.4
  but whose doc remained.

### Changed

- **No breaking changes** for asterwise@0.1.4 consumers. All 59
  existing SDK method names preserved exactly per the curated
  contract in `asterwise-api/_docs/SDK_CONTRACT.md`. Calls like
  `astrology_api.natal_chart()`, `numerology_api.life_path()`,
  `horoscope_api.horoscope_daily()` continue to work unchanged.

### Note for SDK consumers

The following auth-related models are no longer exported from the
top-level `asterwise` package:
- `LoginRequest`, `RegisterRequest`, `ForgotPasswordRequest`,
  `ResetPasswordRequest`, `GoogleAuthRequest`, `AuthorizeConsentBody`,
  `CompatibilityResponse`, `ApiResponseCompatibilityResponse`

These were never part of the documented SDK contract (auth routes
are excluded from the SDK per
asterwise-api/_docs/SDK_CONTRACT.md — auth lives behind the
asterwise dashboard, not the SDK). The model files remain on disk
at `asterwise/models/`; deep imports like
`from asterwise.models.login_request import LoginRequest` continue
to work but are not recommended.

If you were using any of these via `from asterwise import X`, the
intended usage is the asterwise dashboard's web auth flow, not the
programmatic SDK.

### Internal

- SDK regenerated via `bash scripts/generate.sh` against
  `https://api.asterwise.com/openapi-sdk.json` — the canonical SDK
  contract spec.
- The contract that governs which operations are exposed and what
  method names they get is documented in
  `asterwise-api/_docs/SDK_CONTRACT.md` with CI guard in
  asterwise-api/`tests/contract/test_sdk_contract.py` ensuring no
  future drift.
- Test stubs (test/) regenerated; they still have zero assertions
  (F-62 — replacement with real tests scheduled for Session 5 of
  REFINE_PLAN_2026_05.md).

## 0.1.4 — 2026-Q1

Initial public release. 59 curated operations.
