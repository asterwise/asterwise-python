# GocharTransitEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**planet** | **str** |  | 
**planet_id** | **str** |  | [optional] 
**planet_label** | **str** |  | [optional] 
**transit_sign** | **str** |  | 
**transit_sign_id** | **str** |  | [optional] 
**transit_sign_label** | **str** |  | [optional] 
**transit_sign_index** | **int** |  | 
**transit_degree** | **float** |  | 
**transit_tropical_longitude** | **float** |  | [optional] 
**transit_tropical_sign** | **str** |  | [optional] 
**transit_tropical_sign_id** | **str** |  | [optional] 
**transit_tropical_sign_label** | **str** |  | [optional] 
**transit_tropical_sign_index** | **int** |  | [optional] 
**is_retrograde** | **bool** |  | 
**nakshatra** | **str** |  | 
**nakshatra_id** | **str** |  | [optional] 
**nakshatra_label** | **str** |  | [optional] 
**nakshatra_pada** | **int** |  | 
**house_from_moon** | **int** |  | 
**house_from_lagna** | **int** |  | 
**is_favorable_from_moon** | **bool** |  | 
**is_favorable_from_lagna** | **bool** |  | 
**bindu_override** | **bool** | True when the bindus in ashtakavarga_score decided is_favorable_from_moon and is_favorable_from_lagna (5 or more: favorable; 3 or fewer: unfavorable) instead of the house from the Moon or Lagna. By the old rule many bindus give good results even in the 6th, 8th or 12th house, and few hold them back even in a good one. False when the score is 4 or unavailable and the house rule stands. | [optional] [default to False]
**sign_until** | **str** |  | [optional] 
**sign_returns_on** | **str** |  | [optional] 
**transit_outlook** | **str** |  | [optional] 
**transit_outlook_label** | **str** |  | [optional] 
**helped_by** | **List[str]** | The facts that speak for this transit, the weightiest first. Can be empty. | [optional] 
**held_back_by** | **List[str]** | The facts that speak against this transit, the weightiest first. Can be empty. | [optional] 
**vedha_active** | **bool** | True when another planet stands in the obstructing (vedha) house. Vedha takes away from a good result, so it is looked for only while quality is favorable. | 
**vedha_blocking_planet** | **str** |  | 
**vedha_blocking_planet_id** | **str** |  | [optional] 
**vedha_blocking_planet_label** | **str** |  | [optional] 
**ashtakavarga_score** | **int** |  | 
**ashtakavarga_score_reduced** | **int** |  | [optional] 
**favorable_reason** | **str** |  | [optional] 
**interpretation** | **str** | The reading for this chart on this day: where the planet is and until when, the good side, the side that asks for care, or both (by transit_outlook), and one step to take. The line of the old texts for the house is in house_rule_interpretation. | 
**themes** | **List[str]** | The areas of life of this house from the Moon, in a few words. | 
**quality** | **str** | Final verdict, &#39;favorable&#39; or &#39;unfavorable&#39;. Always matches is_favorable_from_moon, bindu override included. | 
**quality_label** | **str** |  | [optional] 
**house_rule_quality** | **str** |  | [optional] 
**house_rule_quality_label** | **str** |  | [optional] 
**house_rule_interpretation** | **str** |  | [optional] 
**house_rule_themes** | **List[str]** | The same areas of life as in themes. Kept for existing callers. | [optional] 

## Example

```python
from asterwise.models.gochar_transit_entry import GocharTransitEntry

# TODO update the JSON string below
json = "{}"
# create an instance of GocharTransitEntry from a JSON string
gochar_transit_entry_instance = GocharTransitEntry.from_json(json)
# print the JSON string representation of the object
print(GocharTransitEntry.to_json())

# convert the object into a dict
gochar_transit_entry_dict = gochar_transit_entry_instance.to_dict()
# create an instance of GocharTransitEntry from a dict
gochar_transit_entry_from_dict = GocharTransitEntry.from_dict(gochar_transit_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


