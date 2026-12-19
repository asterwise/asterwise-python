# TransitsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_type** | **str** | Lunar node used for Rahu and Ketu in this answer: \&quot;mean\&quot; or \&quot;true\&quot; (the request&#39;s node_type). | [optional] [default to 'mean']
**zodiac** | **str** | Zodiac used for every event: sidereal (Vedic, default) or tropical (Western). | [optional] [default to 'sidereal']
**zodiac_label** | **str** |  | [optional] 
**ayanamsa** | **str** | Ayanamsa used: lahiri (default), raman, kp, or tropical (no ayanamsa). | [optional] [default to 'lahiri']
**ingresses** | [**List[IngressEvent]**](IngressEvent.md) | All sign ingress events in the requested date range, Moon sign changes included. Covers all 9 Vedic planets: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu (Rahu/Ketu are the mean nodes). | 
**stations** | [**List[StationEvent]**](StationEvent.md) | All retrograde and direct station events in the requested date range. Only the 7 classical planets (Sun through Saturn) have stations. Rahu and Ketu are always excluded from this list. | 

## Example

```python
from asterwise.models.transits_response import TransitsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TransitsResponse from a JSON string
transits_response_instance = TransitsResponse.from_json(json)
# print the JSON string representation of the object
print(TransitsResponse.to_json())

# convert the object into a dict
transits_response_dict = transits_response_instance.to_dict()
# create an instance of TransitsResponse from a dict
transits_response_from_dict = TransitsResponse.from_dict(transits_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


