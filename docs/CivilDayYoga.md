# CivilDayYoga


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** | Start. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**end** | **str** | End. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**start_utc** | **str** |  | [optional] 
**end_utc** | **str** |  | [optional] 
**nature** | **str** |  | [optional] 
**nature_label** | **str** |  | [optional] 
**index** | **int** |  | 
**number** | **int** |  | 
**name** | **str** |  | 
**id** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**is_inauspicious** | **bool** |  | 

## Example

```python
from asterwise.models.civil_day_yoga import CivilDayYoga

# TODO update the JSON string below
json = "{}"
# create an instance of CivilDayYoga from a JSON string
civil_day_yoga_instance = CivilDayYoga.from_json(json)
# print the JSON string representation of the object
print(CivilDayYoga.to_json())

# convert the object into a dict
civil_day_yoga_dict = civil_day_yoga_instance.to_dict()
# create an instance of CivilDayYoga from a dict
civil_day_yoga_from_dict = CivilDayYoga.from_dict(civil_day_yoga_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


