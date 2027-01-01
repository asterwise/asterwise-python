# asterwise.AdvancedApi

All URIs are relative to *https://api.asterwise.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**ashtakavarga**](AdvancedApi.md#ashtakavarga) | **POST** /v1/astro/ashtakavarga | Ashtakavarga
[**ashtottari_dasha**](AdvancedApi.md#ashtottari_dasha) | **POST** /v1/astro/ashtottari | Ashtottari Dasha
[**divisional_charts**](AdvancedApi.md#divisional_charts) | **POST** /v1/astro/divisional | Divisional charts — Varga
[**strength**](AdvancedApi.md#strength) | **POST** /v1/astro/strength | Calculate planetary strength suite
[**tarabala**](AdvancedApi.md#tarabala) | **POST** /v1/astro/tarabala | Tarabala and Chandrabala
[**transits**](AdvancedApi.md#transits) | **POST** /v1/astro/transits | Planetary transits — Gochar
[**vedic_daily_factors**](AdvancedApi.md#vedic_daily_factors) | **POST** /v1/astro/daily-factors | Vedic daily factors
[**vedic_events**](AdvancedApi.md#vedic_events) | **POST** /v1/astro/events | Vedic events over a date range
[**yogini_dasha**](AdvancedApi.md#yogini_dasha) | **POST** /v1/astro/yogini | Yogini Dasha


# **ashtakavarga**
> ApiResponseAshtakavargaResponse ashtakavarga(ashtakavarga_request)

Ashtakavarga

Computes the Ashtakavarga system for a given birth chart.

**What is Ashtakavarga?**
Ashtakavarga is a Vedic system that assigns benefic points (bindus) to each 
house based on the positions of the 7 classical planets and the Lagna (ascendant). 
It is used to assess the relative strength of each house and to time events 
through transit analysis — a planet transiting a house with more bindus produces 
better results.

**What this endpoint returns:**

- **bhinna** — Bhinna Ashtakavarga (BAV): the raw contribution table for each 
  planet and the Lagna. Each entry maps Sanskrit sign name (Mesha…Meena) to bindus 
  in that sign.

- **bhinna_after_trikona** — BAV after Trikona Shodana (triangular reduction). 
  Points in trinal houses are equalised. Per-planet objects keyed by sign name.

- **bhinna_after_ekadhipatya** — BAV after both Trikona and Ekadhipatya Shodana 
  (lordship reduction, BPHS Ch.70; a sign counts as occupied only when one of the 
  seven grahas is in it). The most refined per-planet table, keyed by sign name.

- **sarva** — Sarva Ashtakavarga (SAV): the raw sum across all 7 planets. 
  Object keyed by sign name. The 12 signs share 337 bindus, about 28 each, so a
  sign with more than 28 is above average.

- **sarva_reduced** — SAV computed from the fully reduced planet tables, the 
  input to Shodhya Pinda. Transit grading uses the raw tables, not these. 
  Keyed by sign name.

- **after_trikona** / **after_ekadhipatya** — legacy: the reductions applied to the 
  summed SAV, kept for backward compatibility. Not classical values (Shodhana is 
  applied per planet); prefer **sarva_reduced**.

**How to use bindus for transit timing:**
When a planet transits a house in its own Bhinna chart, the number of bindus 
in that house indicates how favourable the transit will be. 8 bindus is maximum, 
0 is minimum. In the SAV, a sign with more than 28 bindus (the average) is 
favourable for transits, and the more bindus, the better.

**Ayanamsa:** All positions are sidereal. Default is Lahiri.

Returns Bhinna Ashtakavarga (BAV) and Sarva Ashtakavarga (SAV) scores for all planets and houses.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_ashtakavarga_response import ApiResponseAshtakavargaResponse
from asterwise.models.ashtakavarga_request import AshtakavargaRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    ashtakavarga_request = {"name":"Arjun Mehta","date":"1985-11-12","time":"06:45","location":"Mumbai","ayanamsa":"lahiri"} # AshtakavargaRequest | 

    try:
        # Ashtakavarga
        api_response = api_instance.ashtakavarga(ashtakavarga_request)
        print("The response of AdvancedApi->ashtakavarga:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->ashtakavarga: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ashtakavarga_request** | [**AshtakavargaRequest**](AshtakavargaRequest.md)|  | 

### Return type

[**ApiResponseAshtakavargaResponse**](ApiResponseAshtakavargaResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **ashtottari_dasha**
> ApiResponseUnionAshtottariEndpointResponseAshtottariNotApplicableResponse ashtottari_dasha(ashtottari_request)

Ashtottari Dasha

Computes Ashtottari Dasha periods for a given birth chart.

**What is Ashtottari Dasha?**
Ashtottari Dasha is a 108-year dasha cycle using 8 planets (excluding Ketu).
It is considered applicable only for specific charts where Rahu occupies a
Kendra (1, 4, 7, 10) or Trikona (1, 5, 9) counted from the sign of the Lagna
lord, but not the Lagna itself (BPHS Ch.46 v.17). For a Scorpio or Aquarius
Lagna the stronger co-lord is used.

**Applicability check:**
This endpoint first checks whether Ashtottari applies to the given chart.
If the condition above is not met, the response will contain
`applicable: false` and a reason string instead of dasha periods.

Every response carries `niyama` with both classical conditions:
`rahu_condition` (BPHS Ch.46 v.17, the one applied, as P.V.R. Narasimha Rao
applies it) and `paksha_condition` (BPHS Ch.46 v.23: a day
birth in Krishna paksha or a night birth in Shukla paksha), with
`birth_period` and `paksha`. The v.23 rule is reported, not applied; when it
alone is met the reason says so. It is null when the birth time is unknown or
the Sun does not rise or set at the latitude.

**Starting planet and balance:**
Counting from Ardra, the nakshatras belong to the lords in groups of 4, 3, 4,
3, 4, 3, 4, 3 (Sun, Moon, Mars, Mercury, Saturn — with Abhijit — Jupiter,
Rahu, Venus). Each nakshatra of a group runs an equal share of the lord's
years, and Saturn's four are Purva Ashadha, Uttara
Ashadha's first three padas, Abhijit (276°40′ to 280°53′20″) and the rest of
Shravana. The balance at birth is the part of the lord's years still ahead of
the Moon, counted nakshatra by nakshatra. The first
period starts at birth; its sub-periods are the tail of the full period, and
it carries `dasha_start_date` and `balance_years`.

**Timeline length:** mahadashas follow in order and continue into the next
108-year cycle until the timeline reaches at least age 120 (usually 10 or 11
mahadashas). Before 2026-10-08 only the first 8 were returned.

**The 8 planets and their durations:**
- Sun — 6 years
- Moon — 15 years
- Mars — 8 years
- Mercury — 17 years
- Saturn — 10 years
- Jupiter — 19 years
- Rahu — 12 years
- Venus — 21 years

**Levels:**
- `levels: 1` — returns Maha Dasha periods only
- `levels: 2` — returns Maha Dasha with Antar Dasha sub-periods (default)
- `levels: 3`–`5` — adds Pratyantar, Sookshma and Prana (same rule at every level)

**Date range:** send `from_date` and/or `to_date` (YYYY-MM-DD, UTC) to get
only the periods running in that range, at every level, as in Vimshottari.
A five-level timeline is many megabytes; one year of it is small.
Levels 4 and 5 count as 3 and 10 calls toward the per-minute limit; with
both dates set no more than 10 years apart they count as 1 (as in Vimshottari).

**Date format:** All dates are returned in DD/MM/YYYY format.

**Ayanamsa:** Default is Lahiri; the request's `ayanamsa` is applied.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_union_ashtottari_endpoint_response_ashtottari_not_applicable_response import ApiResponseUnionAshtottariEndpointResponseAshtottariNotApplicableResponse
from asterwise.models.ashtottari_request import AshtottariRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    ashtottari_request = {"name":"James Carter","date":"1983-03-08","time":"09:15","location":"New York, USA","ayanamsa":"lahiri"} # AshtottariRequest | 

    try:
        # Ashtottari Dasha
        api_response = api_instance.ashtottari_dasha(ashtottari_request)
        print("The response of AdvancedApi->ashtottari_dasha:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->ashtottari_dasha: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ashtottari_request** | [**AshtottariRequest**](AshtottariRequest.md)|  | 

### Return type

[**ApiResponseUnionAshtottariEndpointResponseAshtottariNotApplicableResponse**](ApiResponseUnionAshtottariEndpointResponseAshtottariNotApplicableResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **divisional_charts**
> ApiResponseDivisionalResponse divisional_charts(divisional_request)

Divisional charts — Varga

Computes all 16 Vedic divisional charts (Varga charts) for a given
birth date, time, and location.

**What are divisional charts?**
In Vedic astrology, the birth chart (D1) is divided into progressively finer
subdivisions to reveal different areas of life. Each divisional chart isolates
a specific domain — the D9 Navamsha reveals spouse and dharma, the D10 Dashamsha
reveals career, the D60 Shashtyamsha is the most subtle and reveals karmic residue
from past lives.

**The 16 charts returned:**
- D1 — Rashi (natal chart)
- D2 — Hora (wealth)
- D3 — Drekkana (siblings)
- D4 — Chaturthamsha (property)
- D7 — Saptamsha (children)
- D9 — Navamsha (spouse, dharma) — the most consulted divisional chart
- D10 — Dashamsha (career)
- D12 — Dwadashamsha (parents)
- D16 — Shodashamsha (vehicles)
- D20 — Vimshamsha (spirituality)
- D24 — Chaturvimshamsha (education)
- D27 — Bhamsha (vitality)
- D30 — Trimshamsha (misfortunes)
- D40 — Khavedamsha (auspicious effects)
- D45 — Akshavedamsha (all life matters)
- D60 — Shashtyamsha (subtle karmic residue)

Each chart shows every planet's sign placement within that divisional
subdivision, with its dignity there (exalted, debilitated, own sign, friendly,
neutral or enemy) and whether it is vargottama (same sign as in D1). When the
birth time is known, each chart also has its own lagna, every planet's
whole-sign house from that lagna, and a `houses` table per chart (sign, lord
and occupants of each house). Use the D9 alongside the D1 for most
interpretive work.

**Ayanamsa:** All positions are sidereal. Default is Lahiri.

Also known as Varga charts or Amsha charts. Only the requested chart_type is returned. To get all sixteen charts, omit the chart_type parameter.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_divisional_response import ApiResponseDivisionalResponse
from asterwise.models.divisional_request import DivisionalRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    divisional_request = {name=Arjun Mehta, date=1985-11-12, time=06:45, location=Mumbai, ayanamsa=lahiri} # DivisionalRequest | 

    try:
        # Divisional charts — Varga
        api_response = api_instance.divisional_charts(divisional_request)
        print("The response of AdvancedApi->divisional_charts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->divisional_charts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **divisional_request** | [**DivisionalRequest**](DivisionalRequest.md)|  | 

### Return type

[**ApiResponseDivisionalResponse**](ApiResponseDivisionalResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **strength**
> ApiResponseStrengthResponse strength(strength_request)

Calculate planetary strength suite

Builds a composite strength report including shadbala, divisional charts, ashtakavarga, and karakas from birth input. Returns a unified strength payload for all supported modules.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_strength_response import ApiResponseStrengthResponse
from asterwise.models.strength_request import StrengthRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    strength_request = {name=Arjun Mehta, date=1985-11-12, time=06:45, location=Mumbai, ayanamsa=lahiri} # StrengthRequest | 

    try:
        # Calculate planetary strength suite
        api_response = api_instance.strength(strength_request)
        print("The response of AdvancedApi->strength:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->strength: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **strength_request** | [**StrengthRequest**](StrengthRequest.md)|  | 

### Return type

[**ApiResponseStrengthResponse**](ApiResponseStrengthResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Composite strength report across astrology modules |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tarabala**
> ApiResponseTarabalaResponse tarabala(tarabala_request)

Tarabala and Chandrabala

Tarabala and Chandrabala for any date, with the Moon's star and sign change times. For every Moon nakshatra and Moon sign in the range (1 to 31 civil days) it gives the exact start and end, the tara counted from the birth nakshatra with its name and whether it is favourable, and the Moon's house from the natal Moon sign with the chandrabala verdict (Muhurta Chintamani rules). Needs the birth Moon, so a birth time makes it exact; without one the natal Moon may be a star off.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_tarabala_response import ApiResponseTarabalaResponse
from asterwise.models.tarabala_request import TarabalaRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    tarabala_request = {"name":"Arjun Mehta","date":"1985-11-12","time":"06:45","latitude":19.076,"longitude":72.8777,"timezone":"Asia/Kolkata","target_date":"2026-10-12","days":7} # TarabalaRequest | 

    try:
        # Tarabala and Chandrabala
        api_response = api_instance.tarabala(tarabala_request)
        print("The response of AdvancedApi->tarabala:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->tarabala: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tarabala_request** | [**TarabalaRequest**](TarabalaRequest.md)|  | 

### Return type

[**ApiResponseTarabalaResponse**](ApiResponseTarabalaResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **transits**
> ApiResponseTransitsResponse transits(transits_request)

Planetary transits — Gochar

Scans a date range for planetary sign ingresses (Moon included) and retrograde/direct station events, each with its exact UTC time. Lahiri sidereal by default; set ayanamsa to 'tropical' for Western (tropical) sign changes, or 'raman' / 'kp' for those ayanamsas. Also known as Gochar.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_transits_response import ApiResponseTransitsResponse
from asterwise.models.transits_request import TransitsRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    transits_request = {"from_date":"2026-01-01T00:00:00Z","to_date":"2026-12-31T23:59:59Z"} # TransitsRequest | 

    try:
        # Planetary transits — Gochar
        api_response = api_instance.transits(transits_request)
        print("The response of AdvancedApi->transits:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->transits: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transits_request** | [**TransitsRequest**](TransitsRequest.md)|  | 

### Return type

[**ApiResponseTransitsResponse**](ApiResponseTransitsResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transit ingress and station event collections |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **vedic_daily_factors**
> ApiResponseVedicDailyFactorsResponse vedic_daily_factors(vedic_daily_factors_request)

Vedic daily factors

Every classical factor for one person on one day, in one shape, with no weighting. Each factor carries its raw value and range, its frame, the verdict its own rule gives, the rule's source, the significations it touches and the time it holds. Covers the nine gochar transits with bindus and vedha, Sade Sati, Chandra Ashtama, Tarabala and Chandrabala with the Moon's change times, the active Vimshottari dasha lords and the transits aspecting them, same-sign contacts to natal planets with the exact degree crossing, the day's tithi, yoga, karana and vara, and the Moon's phase. Transits are read at target_time (local 12:00 by default) on the day. No weighting and no score: the caller decides what matters.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_vedic_daily_factors_response import ApiResponseVedicDailyFactorsResponse
from asterwise.models.vedic_daily_factors_request import VedicDailyFactorsRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    vedic_daily_factors_request = {"name":"Arjun Mehta","date":"1985-11-12","time":"06:45","latitude":19.076,"longitude":72.8777,"timezone":"Asia/Kolkata","target_date":"2026-10-12"} # VedicDailyFactorsRequest | 

    try:
        # Vedic daily factors
        api_response = api_instance.vedic_daily_factors(vedic_daily_factors_request)
        print("The response of AdvancedApi->vedic_daily_factors:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->vedic_daily_factors: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vedic_daily_factors_request** | [**VedicDailyFactorsRequest**](VedicDailyFactorsRequest.md)|  | 

### Return type

[**ApiResponseVedicDailyFactorsResponse**](ApiResponseVedicDailyFactorsResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **vedic_events**
> ApiResponseRangeEventsResponse vedic_events(vedic_events_request)

Vedic events over a date range

One timeline of everything that happens to a chart over 1 to 31 days, each event with its exact time. Sidereal sign ingresses with the new sign's house from the natal Moon, stations, Moon nakshatra changes with Tarabala, Moon sign changes with Chandrabala, exact degree conjunctions with natal planets, eclipses with their contacts, Purnima and Amavasya (the exact full and new Moon, with the tithi's start and end), and Vimshottari dasha changes (to the day). Each event carries the verdict its own rule gives, or null. No weighting.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_range_events_response import ApiResponseRangeEventsResponse
from asterwise.models.vedic_events_request import VedicEventsRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    vedic_events_request = {"name":"Arjun Mehta","date":"1985-11-12","time":"06:45","latitude":19.076,"longitude":72.8777,"timezone":"Asia/Kolkata","from_date":"2026-10-12","days":7} # VedicEventsRequest | 

    try:
        # Vedic events over a date range
        api_response = api_instance.vedic_events(vedic_events_request)
        print("The response of AdvancedApi->vedic_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->vedic_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vedic_events_request** | [**VedicEventsRequest**](VedicEventsRequest.md)|  | 

### Return type

[**ApiResponseRangeEventsResponse**](ApiResponseRangeEventsResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **yogini_dasha**
> ApiResponseYoginiEndpointResponse yogini_dasha(yogini_request)

Yogini Dasha

Computes Yogini Dasha periods for a given birth chart.

**What is Yogini Dasha?**
Yogini Dasha is a Nakshatra-based dasha system using 8 Yoginis, each ruled 
by a planet. The total cycle is 36 years. It is considered highly accurate
for timing events in the near term and is widely used alongside Vimshottari.

**Timeline:** the opening Yogini runs from birth for its balance, then three
full 36-year cycles follow (past age 108). The first row carries
`dasha_start_date` (when the full period began, before birth) and
`balance_years`; its antardashas are the tail of the full period.

**Antardashas:** each lasts MD years × AD Yogini years / 36, starting from
the Mahadasha's own Yogini (the published proportional rule).

**The 8 Yoginis and their durations:**
- Mangala (Moon) — 1 year
- Pingala (Sun) — 2 years
- Dhanya (Jupiter) — 3 years
- Bhramari (Mars) — 4 years
- Bhadrika (Mercury) — 5 years
- Ulka (Saturn) — 6 years
- Siddha (Venus) — 7 years
- Sankata (Rahu) — 8 years

**Starting Yogini** is determined by the Moon's Nakshatra at birth.

**Levels:**
- `levels: 1` — returns Maha Dasha periods only
- `levels: 2` — returns Maha Dasha with Antar Dasha sub-periods (default)

**Date format:** All dates are returned in DD/MM/YYYY format.

**Ayanamsa:** Default is Lahiri; the request's `ayanamsa` is applied.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_yogini_endpoint_response import ApiResponseYoginiEndpointResponse
from asterwise.models.yogini_request import YoginiRequest
from asterwise.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.asterwise.com
# See configuration.py for a list of all supported configuration parameters.
configuration = asterwise.Configuration(
    host = "https://api.asterwise.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API Key): BearerAuth
configuration = asterwise.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with asterwise.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = asterwise.AdvancedApi(api_client)
    yogini_request = {"name":"James Carter","date":"1983-03-08","time":"09:15","location":"New York, USA","ayanamsa":"lahiri"} # YoginiRequest | 

    try:
        # Yogini Dasha
        api_response = api_instance.yogini_dasha(yogini_request)
        print("The response of AdvancedApi->yogini_dasha:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AdvancedApi->yogini_dasha: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **yogini_request** | [**YoginiRequest**](YoginiRequest.md)|  | 

### Return type

[**ApiResponseYoginiEndpointResponse**](ApiResponseYoginiEndpointResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Authentication failed |  -  |
**403** | Authorization failed |  -  |
**404** | Resource not found |  -  |
**413** | Payload too large |  -  |
**422** | Validation error |  -  |
**429** | Rate limit exceeded |  -  |
**500** | Internal error |  -  |
**502** | Upstream provider error |  -  |
**503** | Service unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

