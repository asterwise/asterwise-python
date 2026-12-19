# LalKitabRemediesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_type** | **str** | Lunar node used for Rahu and Ketu in this answer: \&quot;mean\&quot; or \&quot;true\&quot; (the request&#39;s node_type). | [optional] [default to 'mean']
**system** | **str** |  | 
**ayanamsa** | **str** |  | 
**birth_time_provided** | **bool** | False when no birth time was given: a sunrise chart is used, so the lagna and every house are approximate. | [optional] [default to True]
**ascendant** | [**LalKitabAscendant**](LalKitabAscendant.md) |  | 
**remedies** | [**List[LalKitabPlanetRemedy]**](LalKitabPlanetRemedy.md) | Planets with a doubtful effect and a malefic indication, in the order Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu. | 
**not_remediable** | [**List[LalKitabNotRemediable]**](LalKitabNotRemediable.md) | Planets with a malefic indication but a fixed (grah phal) effect, which Lal Kitab says remedies cannot change. | 
**rin_remedies** | [**List[LalKitabRinRemedy]**](LalKitabRinRemedy.md) |  | 
**rule** | **str** |  | 
**remedy_period** | **Dict[str, object]** | Lal Kitab 1952 pp.36, 154: a remedy works fully in &#x60;min_days&#x60; (40) days, at most &#x60;max_days&#x60; (43); a family remedy runs once a week for &#x60;family_weeks_min&#x60; to &#x60;family_weeks_max&#x60; weeks. With the book&#39;s &#x60;note&#x60;. | 
**remedy_rules** | **List[str]** | Lal Kitab 1952 pp.151-156: how to do remedies (daylight only, a missed day restarts, a blood relative may do them, and more). | [optional] 
**marriage_remedies** | **Dict[str, object]** | Lal Kitab 1952 pp.156-159: remedies done at a wedding. &#x60;note&#x60;, then &#x60;items&#x60;: one per remediable planet, the Venus 6, Venus 4 and Mercury 12 placements, the silver / blanket / dogs remedy with the chart &#x60;conditions&#x60; that call for it, and a general gold gift. | [optional] 
**sources** | **List[str]** |  | 

## Example

```python
from asterwise.models.lal_kitab_remedies_response import LalKitabRemediesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LalKitabRemediesResponse from a JSON string
lal_kitab_remedies_response_instance = LalKitabRemediesResponse.from_json(json)
# print the JSON string representation of the object
print(LalKitabRemediesResponse.to_json())

# convert the object into a dict
lal_kitab_remedies_response_dict = lal_kitab_remedies_response_instance.to_dict()
# create an instance of LalKitabRemediesResponse from a dict
lal_kitab_remedies_response_from_dict = LalKitabRemediesResponse.from_dict(lal_kitab_remedies_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


