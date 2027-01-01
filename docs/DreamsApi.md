# asterwise.DreamsApi

All URIs are relative to *https://api.asterwise.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**dream_interpret**](DreamsApi.md#dream_interpret) | **POST** /v1/dreams/interpret | Find the symbols in a dream
[**dream_symbol**](DreamsApi.md#dream_symbol) | **GET** /v1/dreams/symbol/{name} | Single dream symbol lookup
[**dream_symbols**](DreamsApi.md#dream_symbols) | **GET** /v1/dreams/symbols | Dream symbol database


# **dream_interpret**
> ApiResponseDreamInterpretResponse dream_interpret(dream_interpret_request)

Find the symbols in a dream

Send a dream as the dreamer tells it, in English, and get back the dream symbols it names, with their meanings and the situations it matches. Returns every symbol the text names, in the order it names them, each with the situations whose words the text also uses and the full symbol. Found by matching words against names and aliases (singular, plural and common verb forms), longest name first: the same text always gives the same answer, and nothing is generated. It does not read negation ("there was no snake" still finds Snake).

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_dream_interpret_response import ApiResponseDreamInterpretResponse
from asterwise.models.dream_interpret_request import DreamInterpretRequest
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
    api_instance = asterwise.DreamsApi(api_client)
    dream_interpret_request = asterwise.DreamInterpretRequest() # DreamInterpretRequest | 

    try:
        # Find the symbols in a dream
        api_response = api_instance.dream_interpret(dream_interpret_request)
        print("The response of DreamsApi->dream_interpret:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DreamsApi->dream_interpret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dream_interpret_request** | [**DreamInterpretRequest**](DreamInterpretRequest.md)|  | 

### Return type

[**ApiResponseDreamInterpretResponse**](ApiResponseDreamInterpretResponse.md)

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

# **dream_symbol**
> ApiResponseDreamSymbol dream_symbol(name)

Single dream symbol lookup

One dream symbol by slug, name or alias, in any case, singular or plural: 'snake', 'Snakes', 'serpent', 'teeth falling out'. Returns the traditional reading and its situations, the Jungian reading and archetype, the Indian texts' reading where they name the image, and related symbols. An unknown name answers 404 with the nearest symbols.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_dream_symbol import ApiResponseDreamSymbol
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
    api_instance = asterwise.DreamsApi(api_client)
    name = 'name_example' # str | 

    try:
        # Single dream symbol lookup
        api_response = api_instance.dream_symbol(name)
        print("The response of DreamsApi->dream_symbol:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DreamsApi->dream_symbol: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**|  | 

### Return type

[**ApiResponseDreamSymbol**](ApiResponseDreamSymbol.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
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

# **dream_symbols**
> ApiResponseDreamSymbolListResponse dream_symbols(category=category, q=q, archetype=archetype, tone=tone, letter=letter, limit=limit, offset=offset)

Dream symbol database

Search and filter the dream symbol database, with every reading of each symbol. Each symbol has the classic Western dream-book reading with its situations, a Jungian reading and archetype, and the classical Indian dream texts' reading where those texts name the image. Filter by `category`, `archetype`, `tone` or first `letter`; search names and aliases with `q` (best match first). Without `limit` every match is returned; with it, page through the matches with `offset` and `next_offset`.

### Example

* Bearer (API Key) Authentication (BearerAuth):

```python
import asterwise
from asterwise.models.api_response_dream_symbol_list_response import ApiResponseDreamSymbolListResponse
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
    api_instance = asterwise.DreamsApi(api_client)
    category = 'category_example' # str | Filter by category: animals, nature, people, places, objects, actions, body, abstract. (optional)
    q = 'q_example' # str | Search names and aliases (singular or plural, any case); themes match too. Best match first. (optional)
    archetype = 'archetype_example' # str | Filter by Jungian archetype id: self, shadow, anima, animus, persona, great_mother, wise_old_man, trickster, hero. (optional)
    tone = 'tone_example' # str | Filter by emotional tone: anxiety, transformation, auspicious, warning, grief, power, healing, clarity, confusion, neutral. (optional)
    letter = 'letter_example' # str | Only symbols whose name starts with this letter. (optional)
    limit = 56 # int | Most symbols in this answer (1-500). Without it, every match is returned. (optional)
    offset = 0 # int | Skip this many matches (for paging with `limit`). (optional) (default to 0)

    try:
        # Dream symbol database
        api_response = api_instance.dream_symbols(category=category, q=q, archetype=archetype, tone=tone, letter=letter, limit=limit, offset=offset)
        print("The response of DreamsApi->dream_symbols:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DreamsApi->dream_symbols: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **category** | **str**| Filter by category: animals, nature, people, places, objects, actions, body, abstract. | [optional] 
 **q** | **str**| Search names and aliases (singular or plural, any case); themes match too. Best match first. | [optional] 
 **archetype** | **str**| Filter by Jungian archetype id: self, shadow, anima, animus, persona, great_mother, wise_old_man, trickster, hero. | [optional] 
 **tone** | **str**| Filter by emotional tone: anxiety, transformation, auspicious, warning, grief, power, healing, clarity, confusion, neutral. | [optional] 
 **letter** | **str**| Only symbols whose name starts with this letter. | [optional] 
 **limit** | **int**| Most symbols in this answer (1-500). Without it, every match is returned. | [optional] 
 **offset** | **int**| Skip this many matches (for paging with &#x60;limit&#x60;). | [optional] [default to 0]

### Return type

[**ApiResponseDreamSymbolListResponse**](ApiResponseDreamSymbolListResponse.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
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

