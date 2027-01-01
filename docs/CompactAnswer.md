# CompactAnswer

The answer to a request with `compact` set to true. See https://docs.asterwise.com/reference/compact-answers/.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**success** | **bool** | True if the request succeeded | [optional] [default to True]
**message** | **str** | Human-readable status message | [optional] [default to 'success']
**data** | **Dict[str, object]** | The short answer, exactly as the API sent it | 
**key_labels** | **Dict[str, str]** |  | [optional] 
**places_used** | [**List[PlaceUsed]**](PlaceUsed.md) |  | [optional] 

## Example

```python
from asterwise.models.compact_answer import CompactAnswer

# TODO update the JSON string below
json = "{}"
# create an instance of CompactAnswer from a JSON string
compact_answer_instance = CompactAnswer.from_json(json)
# print the JSON string representation of the object
print(CompactAnswer.to_json())

# convert the object into a dict
compact_answer_dict = compact_answer_instance.to_dict()
# create an instance of CompactAnswer from a dict
compact_answer_from_dict = CompactAnswer.from_dict(compact_answer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


