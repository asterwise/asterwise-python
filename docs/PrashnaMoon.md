# PrashnaMoon


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**longitude** | **float** |  | 
**rashi_index** | **int** |  | 
**rashi** | **str** |  | 
**rashi_id** | **str** |  | [optional] 
**rashi_label** | **str** |  | [optional] 
**nakshatra** | **str** |  | 
**nakshatra_id** | **str** |  | [optional] 
**nakshatra_label** | **str** |  | [optional] 
**phase** | **str** |  | 
**phase_label** | **str** |  | [optional] 
**dignity** | **str** |  | 
**dignity_label** | **str** |  | [optional] 
**void_of_course** | **bool** |  | 
**afflicted_moon** | **bool** |  | 
**applying_to_benefic** | **bool** |  | 

## Example

```python
from asterwise.models.prashna_moon import PrashnaMoon

# TODO update the JSON string below
json = "{}"
# create an instance of PrashnaMoon from a JSON string
prashna_moon_instance = PrashnaMoon.from_json(json)
# print the JSON string representation of the object
print(PrashnaMoon.to_json())

# convert the object into a dict
prashna_moon_dict = prashna_moon_instance.to_dict()
# create an instance of PrashnaMoon from a dict
prashna_moon_from_dict = PrashnaMoon.from_dict(prashna_moon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


