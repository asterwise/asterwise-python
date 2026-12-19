# LalKitabAnnualChartRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **str** |  | [optional] 
**name** | **str** | Person name associated with the birth record | [optional] [default to 'Chart']
**var_date** | **str** | Birth date in YYYY-MM-DD format | 
**time** | **str** |  | [optional] 
**latitude** | **float** |  | [optional] 
**longitude** | **float** |  | [optional] 
**timezone** | **str** |  | [optional] 
**utc_offset** | **str** |  | [optional] 
**ayanamsa** | **str** | Sidereal ayanamsa used to cast the birth chart: lahiri (default), raman or kp. Tropical is rejected: Lal Kitab starts from the sidereal Indian chart. | [optional] [default to 'lahiri']
**node_type** | **str** | Lunar node for Rahu and Ketu: \&quot;mean\&quot; (the mean node, the default) or \&quot;true\&quot; (the true, osculating node). Ketu is always exactly opposite Rahu. One value applies to every calculation in the request. | [optional] [default to 'mean']
**age** | **int** | Year of life, 1-120: from birth to the first birthday is year 1, so a person with 43 full years is in year 44. | 

## Example

```python
from asterwise.models.lal_kitab_annual_chart_request import LalKitabAnnualChartRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LalKitabAnnualChartRequest from a JSON string
lal_kitab_annual_chart_request_instance = LalKitabAnnualChartRequest.from_json(json)
# print the JSON string representation of the object
print(LalKitabAnnualChartRequest.to_json())

# convert the object into a dict
lal_kitab_annual_chart_request_dict = lal_kitab_annual_chart_request_instance.to_dict()
# create an instance of LalKitabAnnualChartRequest from a dict
lal_kitab_annual_chart_request_from_dict = LalKitabAnnualChartRequest.from_dict(lal_kitab_annual_chart_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


