# CivilDayNakshatra


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** | Start. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**end** | **str** | End. ISO 8601 local time with UTC offset, e.g. 2026-11-06T10:31:09+05:30. | 
**start_utc** | **str** |  | [optional] 
**end_utc** | **str** |  | [optional] 
**nature** | **str** |  | [optional] 
**nature_label** | **str** |  | [optional] 
**index** | **int** | 0 &#x3D; Ashwini ... 26 &#x3D; Revati. | 
**number** | **int** | 1 to 27. | 
**name** | **str** |  | 
**id** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**lord** | **str** | Vimshottari lord. | 
**lord_id** | **str** |  | [optional] 
**lord_label** | **str** |  | [optional] 
**padas** | [**List[DayPada]**](DayPada.md) |  | [optional] 

## Example

```python
from asterwise.models.civil_day_nakshatra import CivilDayNakshatra

# TODO update the JSON string below
json = "{}"
# create an instance of CivilDayNakshatra from a JSON string
civil_day_nakshatra_instance = CivilDayNakshatra.from_json(json)
# print the JSON string representation of the object
print(CivilDayNakshatra.to_json())

# convert the object into a dict
civil_day_nakshatra_dict = civil_day_nakshatra_instance.to_dict()
# create an instance of CivilDayNakshatra from a dict
civil_day_nakshatra_from_dict = CivilDayNakshatra.from_dict(civil_day_nakshatra_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


