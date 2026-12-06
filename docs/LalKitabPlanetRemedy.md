# LalKitabPlanetRemedy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**planet** | **str** |  | 
**planet_id** | **str** |  | [optional] 
**planet_label** | **str** |  | [optional] 
**lk_house** | **int** |  | 
**rashi** | **str** |  | 
**rashi_id** | **str** |  | [optional] 
**rashi_label** | **str** |  | [optional] 
**pucca_ghar** | **bool** |  | 
**uchcha** | **bool** |  | 
**neecha** | **bool** |  | 
**effect** | **str** | Always &#39;doubtful&#39; here: only planets with a doubtful (rashi phal) effect can be remedied. | 
**effect_label** | **str** |  | [optional] 
**malefic_reasons** | **List[str]** | Why this placement is generally malefic. | 
**remedies** | [**List[LalKitabRemedyItem]**](LalKitabRemedyItem.md) | Remedies the book gives for this planet in this house; empty when it gives none. | 
**quick_remedy** | **str** |  | [optional] 
**protection** | **Dict[str, str]** |  | [optional] 
**malefic_signs** | **str** |  | [optional] 
**helpful** | **str** |  | [optional] 
**helper_remedy** | **str** |  | [optional] 
**helped_by** | **Dict[str, object]** |  | [optional] 

## Example

```python
from asterwise.models.lal_kitab_planet_remedy import LalKitabPlanetRemedy

# TODO update the JSON string below
json = "{}"
# create an instance of LalKitabPlanetRemedy from a JSON string
lal_kitab_planet_remedy_instance = LalKitabPlanetRemedy.from_json(json)
# print the JSON string representation of the object
print(LalKitabPlanetRemedy.to_json())

# convert the object into a dict
lal_kitab_planet_remedy_dict = lal_kitab_planet_remedy_instance.to_dict()
# create an instance of LalKitabPlanetRemedy from a dict
lal_kitab_planet_remedy_from_dict = LalKitabPlanetRemedy.from_dict(lal_kitab_planet_remedy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


