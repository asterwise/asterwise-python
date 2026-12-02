# SadeSatiResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**birth_time_provided** | **bool** | True when a birth time was supplied. False when it was not: house, Ascendant and Moon-dependent results then carry the accuracy limits of an unknown birth time. | [optional] [default to True]
**natal_moon_sign** | **str** |  | 
**natal_moon_sign_id** | **str** |  | [optional] 
**natal_moon_sign_label** | **str** |  | [optional] 
**natal_moon_sign_index** | **int** |  | 
**sade_sati_signs** | **Dict[str, object]** |  | 
**is_currently_active** | **bool** |  | [optional] 
**current_phase** | **str** |  | [optional] 
**current_phase_label** | **str** |  | [optional] 
**current_phase_description** | **str** |  | [optional] 
**intensity_score** | **int** |  | [optional] 
**intensity_label** | **str** |  | [optional] 
**intensity_label_text** | **str** |  | [optional] 
**next_sade_sati** | **Dict[str, object]** |  | [optional] 
**all_periods** | [**List[SadeSatiPeriod]**](SadeSatiPeriod.md) |  | [optional] 
**small_panoti** | [**List[SmallPanotiPeriod]**](SmallPanotiPeriod.md) | Every Small Panoti in the same range, each to Saturn&#39;s final exit from the sign. | [optional] 
**is_small_panoti_active** | **bool** |  | [optional] 
**current_small_panoti_position** | **int** |  | [optional] 
**mitigated_by_own_sign** | **bool** |  | [optional] 
**mitigated_by_exaltation** | **bool** |  | [optional] 

## Example

```python
from asterwise.models.sade_sati_response import SadeSatiResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SadeSatiResponse from a JSON string
sade_sati_response_instance = SadeSatiResponse.from_json(json)
# print the JSON string representation of the object
print(SadeSatiResponse.to_json())

# convert the object into a dict
sade_sati_response_dict = sade_sati_response_instance.to_dict()
# create an instance of SadeSatiResponse from a dict
sade_sati_response_from_dict = SadeSatiResponse.from_dict(sade_sati_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


