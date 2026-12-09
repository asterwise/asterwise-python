# DreamInterpretRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** | The dream as the dreamer tells it, in English (up to 5,000 characters). | 
**max_symbols** | **int** | Most symbols to return (1-25), in the order the text names them. | [optional] [default to 10]

## Example

```python
from asterwise.models.dream_interpret_request import DreamInterpretRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DreamInterpretRequest from a JSON string
dream_interpret_request_instance = DreamInterpretRequest.from_json(json)
# print the JSON string representation of the object
print(DreamInterpretRequest.to_json())

# convert the object into a dict
dream_interpret_request_dict = dream_interpret_request_instance.to_dict()
# create an instance of DreamInterpretRequest from a dict
dream_interpret_request_from_dict = DreamInterpretRequest.from_dict(dream_interpret_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


