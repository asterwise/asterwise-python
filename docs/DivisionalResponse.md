# DivisionalResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**d1** | **Dict[str, object]** |  | 
**d2** | **Dict[str, object]** |  | 
**d3** | **Dict[str, object]** |  | 
**d4** | **Dict[str, object]** |  | 
**d7** | **Dict[str, object]** |  | 
**d9** | **Dict[str, object]** |  | 
**d10** | **Dict[str, object]** |  | 
**d12** | **Dict[str, object]** |  | 
**d16** | **Dict[str, object]** |  | 
**d20** | **Dict[str, object]** |  | 
**d24** | **Dict[str, object]** |  | 
**d27** | **Dict[str, object]** |  | 
**d30** | **Dict[str, object]** |  | 
**d40** | **Dict[str, object]** |  | 
**d45** | **Dict[str, object]** |  | 
**d60** | **Dict[str, object]** |  | 
**houses** | **Dict[str, object]** |  | [optional] 
**birth_time_provided** | **bool** | Whether a precise birth time was provided. False when birth time was not supplied or treated as unknown — calculations using this field will have lagna-dependent accuracy limits. | [optional] [default to True]

## Example

```python
from asterwise.models.divisional_response import DivisionalResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DivisionalResponse from a JSON string
divisional_response_instance = DivisionalResponse.from_json(json)
# print the JSON string representation of the object
print(DivisionalResponse.to_json())

# convert the object into a dict
divisional_response_dict = divisional_response_instance.to_dict()
# create an instance of DivisionalResponse from a dict
divisional_response_from_dict = DivisionalResponse.from_dict(divisional_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


