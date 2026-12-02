# ZodiacCompatibilityResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sign1** | **str** |  | 
**sign1_id** | **str** |  | [optional] 
**sign1_label** | **str** |  | [optional] 
**sign2** | **str** |  | 
**sign2_id** | **str** |  | [optional] 
**sign2_label** | **str** |  | [optional] 
**element1** | **str** |  | 
**element1_label** | **str** |  | [optional] 
**element2** | **str** |  | 
**element2_label** | **str** |  | [optional] 
**modality1** | **str** |  | 
**modality1_label** | **str** |  | [optional] 
**modality2** | **str** |  | 
**modality2_label** | **str** |  | [optional] 
**element_affinity** | **str** | harmonious | neutral | challenging. From an Asterwise heuristic score: same element 80, fire–air and earth–water 85, other pairs 40–50 (harmonious ≥ 78, neutral ≥ 55). | 
**element_affinity_label** | **str** |  | [optional] 
**modality_affinity** | **str** | harmonious | neutral | challenging. From an Asterwise heuristic score (cardinal–mutable 75, fixed–mutable 70, mutable–mutable 65, cardinal–cardinal and fixed–fixed 55, cardinal–fixed 50; harmonious ≥ 78, neutral ≥ 55). | 
**modality_affinity_label** | **str** |  | [optional] 
**overall_score** | **int** | Mean of the element and modality heuristic scores (0–100) | 
**description** | **str** |  | 

## Example

```python
from asterwise.models.zodiac_compatibility_response import ZodiacCompatibilityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ZodiacCompatibilityResponse from a JSON string
zodiac_compatibility_response_instance = ZodiacCompatibilityResponse.from_json(json)
# print the JSON string representation of the object
print(ZodiacCompatibilityResponse.to_json())

# convert the object into a dict
zodiac_compatibility_response_dict = zodiac_compatibility_response_instance.to_dict()
# create an instance of ZodiacCompatibilityResponse from a dict
zodiac_compatibility_response_from_dict = ZodiacCompatibilityResponse.from_dict(zodiac_compatibility_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


