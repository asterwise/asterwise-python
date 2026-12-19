# TransitsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_date** | **str** | Start of the date range to scan, in YYYY-MM-DD format. | 
**to_date** | **str** | End of the date range to scan, in YYYY-MM-DD format. Maximum range is 3 years (1095 days) from from_date. | 
**ayanamsa** | **str** | Zodiac for the sign changes. lahiri (default), raman and kp are sidereal ayanamsas (Vedic). tropical is the Western zodiac with no ayanamsa, so ingresses become Western sign changes (Sun into Aries at the March equinox, Moon sign changes every ~2.5 days). Station moments do not depend on this; only their reported longitude does. | [optional] [default to 'lahiri']
**node_type** | **str** | Lunar node for Rahu and Ketu: \&quot;mean\&quot; (the mean node, the default) or \&quot;true\&quot; (the true, osculating node). Ketu is always exactly opposite Rahu. One value applies to every calculation in the request. | [optional] [default to 'mean']

## Example

```python
from asterwise.models.transits_request import TransitsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TransitsRequest from a JSON string
transits_request_instance = TransitsRequest.from_json(json)
# print the JSON string representation of the object
print(TransitsRequest.to_json())

# convert the object into a dict
transits_request_dict = transits_request_instance.to_dict()
# create an instance of TransitsRequest from a dict
transits_request_from_dict = TransitsRequest.from_dict(transits_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


