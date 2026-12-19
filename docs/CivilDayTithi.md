# CivilDayTithi


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** | Start. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**end** | **str** | End. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**start_utc** | **str** |  | [optional] 
**end_utc** | **str** |  | [optional] 
**nature** | **str** |  | [optional] 
**nature_label** | **str** |  | [optional] 
**number** | **int** | 1 to 30 (1-15 Shukla, 16-30 Krishna). | 
**name** | **str** |  | 
**id** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**paksha** | **str** | Shukla or Krishna. | 
**paksha_id** | **str** |  | [optional] 
**paksha_label** | **str** |  | [optional] 
**fivefold** | **str** | Nanda, Bhadra, Jaya, Rikta or Purna. | 
**fivefold_id** | **str** |  | [optional] 
**fivefold_label** | **str** |  | [optional] 
**is_chidra** | **bool** |  | 

## Example

```python
from asterwise.models.civil_day_tithi import CivilDayTithi

# TODO update the JSON string below
json = "{}"
# create an instance of CivilDayTithi from a JSON string
civil_day_tithi_instance = CivilDayTithi.from_json(json)
# print the JSON string representation of the object
print(CivilDayTithi.to_json())

# convert the object into a dict
civil_day_tithi_dict = civil_day_tithi_instance.to_dict()
# create an instance of CivilDayTithi from a dict
civil_day_tithi_from_dict = CivilDayTithi.from_dict(civil_day_tithi_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


