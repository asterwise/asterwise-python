# ApiResponseCardOfDayResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**success** | **bool** | True if the request succeeded | [optional] [default to True]
**message** | **str** | Human-readable status message | [optional] [default to 'success']
**data** | [**CardOfDayResponse**](CardOfDayResponse.md) | The endpoint response payload | 
**key_labels** | **Dict[str, str]** |  | [optional] 
**places_used** | [**List[PlaceUsed]**](PlaceUsed.md) |  | [optional] 

## Example

```python
from asterwise.models.api_response_card_of_day_response import ApiResponseCardOfDayResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ApiResponseCardOfDayResponse from a JSON string
api_response_card_of_day_response_instance = ApiResponseCardOfDayResponse.from_json(json)
# print the JSON string representation of the object
print(ApiResponseCardOfDayResponse.to_json())

# convert the object into a dict
api_response_card_of_day_response_dict = api_response_card_of_day_response_instance.to_dict()
# create an instance of ApiResponseCardOfDayResponse from a dict
api_response_card_of_day_response_from_dict = ApiResponseCardOfDayResponse.from_dict(api_response_card_of_day_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


