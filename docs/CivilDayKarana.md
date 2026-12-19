# CivilDayKarana


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** | Start. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**end** | **str** | End. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**start_utc** | **str** |  | [optional] 
**end_utc** | **str** |  | [optional] 
**nature** | **str** |  | [optional] 
**nature_label** | **str** |  | [optional] 
**number** | **int** | 1 to 60 within the lunar month. | 
**name** | **str** |  | 
**id** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**lord** | **str** |  | [optional] 
**lord_id** | **str** |  | [optional] 
**lord_label** | **str** |  | [optional] 
**is_vishti** | **bool** | Vishti karana, also called Bhadra. | 

## Example

```python
from asterwise.models.civil_day_karana import CivilDayKarana

# TODO update the JSON string below
json = "{}"
# create an instance of CivilDayKarana from a JSON string
civil_day_karana_instance = CivilDayKarana.from_json(json)
# print the JSON string representation of the object
print(CivilDayKarana.to_json())

# convert the object into a dict
civil_day_karana_dict = civil_day_karana_instance.to_dict()
# create an instance of CivilDayKarana from a dict
civil_day_karana_from_dict = CivilDayKarana.from_dict(civil_day_karana_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


