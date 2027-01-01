# AppApiResponseApiResponseCompatibilityResponse1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**success** | **bool** | True if the request succeeded | [optional] [default to True]
**message** | **str** | Human-readable status message | [optional] [default to 'success']
**data** | [**AppApiSchemasWesternCompatibilityResponse**](AppApiSchemasWesternCompatibilityResponse.md) | The endpoint response payload | 
**key_labels** | **Dict[str, str]** |  | [optional] 
**places_used** | [**List[PlaceUsed]**](PlaceUsed.md) |  | [optional] 

## Example

```python
from asterwise.models.app_api_response_api_response_compatibility_response1 import AppApiResponseApiResponseCompatibilityResponse1

# TODO update the JSON string below
json = "{}"
# create an instance of AppApiResponseApiResponseCompatibilityResponse1 from a JSON string
app_api_response_api_response_compatibility_response1_instance = AppApiResponseApiResponseCompatibilityResponse1.from_json(json)
# print the JSON string representation of the object
print(AppApiResponseApiResponseCompatibilityResponse1.to_json())

# convert the object into a dict
app_api_response_api_response_compatibility_response1_dict = app_api_response_api_response_compatibility_response1_instance.to_dict()
# create an instance of AppApiResponseApiResponseCompatibilityResponse1 from a dict
app_api_response_api_response_compatibility_response1_from_dict = AppApiResponseApiResponseCompatibilityResponse1.from_dict(app_api_response_api_response_compatibility_response1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


