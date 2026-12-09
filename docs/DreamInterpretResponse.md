# DreamInterpretResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**symbols_found** | **int** | Number of different symbols the text names (before &#x60;max_symbols&#x60;). | 
**matches** | [**List[DreamInterpretMatch]**](DreamInterpretMatch.md) | Symbols in the order the text first names them. | 
**tone_counts** | **Dict[str, int]** | How many of the returned symbols carry each emotional tone, most frequent first. | 

## Example

```python
from asterwise.models.dream_interpret_response import DreamInterpretResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DreamInterpretResponse from a JSON string
dream_interpret_response_instance = DreamInterpretResponse.from_json(json)
# print the JSON string representation of the object
print(DreamInterpretResponse.to_json())

# convert the object into a dict
dream_interpret_response_dict = dream_interpret_response_instance.to_dict()
# create an instance of DreamInterpretResponse from a dict
dream_interpret_response_from_dict = DreamInterpretResponse.from_dict(dream_interpret_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


