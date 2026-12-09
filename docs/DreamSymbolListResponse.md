# DreamSymbolListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** | Number of symbols in this answer (this page). | 
**matched** | **int** |  | [optional] 
**offset** | **int** |  | [optional] 
**next_offset** | **int** |  | [optional] 
**category_filter** | **str** |  | [optional] 
**query** | **str** |  | [optional] 
**symbols** | [**List[DreamSymbol]**](DreamSymbol.md) | Dream symbols: sorted by name, or best match first when &#x60;q&#x60; is given. | 

## Example

```python
from asterwise.models.dream_symbol_list_response import DreamSymbolListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DreamSymbolListResponse from a JSON string
dream_symbol_list_response_instance = DreamSymbolListResponse.from_json(json)
# print the JSON string representation of the object
print(DreamSymbolListResponse.to_json())

# convert the object into a dict
dream_symbol_list_response_dict = dream_symbol_list_response_instance.to_dict()
# create an instance of DreamSymbolListResponse from a dict
dream_symbol_list_response_from_dict = DreamSymbolListResponse.from_dict(dream_symbol_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


