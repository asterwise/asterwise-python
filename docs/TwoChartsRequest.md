# TwoChartsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**person1** | [**WesternBirthInput**](WesternBirthInput.md) | Birth data of the first person. | 
**person2** | [**WesternBirthInput**](WesternBirthInput.md) | Birth data of the second person. | 
**compact** | **bool** | Set true for a shorter answer with the same facts, made for AI and voice apps that pay for every character they read. Repeated text is said once and fixed ids that only repeat a name are left out. See https://docs.asterwise.com/reference/compact-answers/. Default: the full answer. | [optional] [default to False]
**max_orb** | **float** |  | [optional] 

## Example

```python
from asterwise.models.two_charts_request import TwoChartsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TwoChartsRequest from a JSON string
two_charts_request_instance = TwoChartsRequest.from_json(json)
# print the JSON string representation of the object
print(TwoChartsRequest.to_json())

# convert the object into a dict
two_charts_request_dict = two_charts_request_instance.to_dict()
# create an instance of TwoChartsRequest from a dict
two_charts_request_from_dict = TwoChartsRequest.from_dict(two_charts_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


