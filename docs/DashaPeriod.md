# DashaPeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**planet** | **str** | Dasha lord for this period | 
**planet_id** | **str** |  | [optional] 
**planet_label** | **str** |  | [optional] 
**start_jd** | **float** | Julian day at period start | 
**end_jd** | **float** | Julian day at period end | 
**start_date** | **str** | Period start, DD/MM/YYYY (UTC calendar date). The first Mahadasha row starts at birth. | 
**end_date** | **str** | Period end, DD/MM/YYYY (UTC calendar date) | 
**sub** | [**List[DashaPeriod]**](DashaPeriod.md) |  | [optional] 
**dasha_start_date** | **str** |  | [optional] 
**balance_years** | **float** |  | [optional] 
**modern_summary** | **str** |  | [optional] 
**outlook** | **str** |  | [optional] 
**outlook_label** | **str** |  | [optional] 

## Example

```python
from asterwise.models.dasha_period import DashaPeriod

# TODO update the JSON string below
json = "{}"
# create an instance of DashaPeriod from a JSON string
dasha_period_instance = DashaPeriod.from_json(json)
# print the JSON string representation of the object
print(DashaPeriod.to_json())

# convert the object into a dict
dasha_period_dict = dasha_period_instance.to_dict()
# create an instance of DashaPeriod from a dict
dasha_period_from_dict = DashaPeriod.from_dict(dasha_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


