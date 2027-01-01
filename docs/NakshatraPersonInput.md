# NakshatraPersonInput

A person known by janma nakshatra and pada instead of birth details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Person&#39;s name. Not used in the calculation. | [optional] [default to 'Chart']
**nakshatra** | **int** or **str** | Janma nakshatra, the Moon&#39;s nakshatra at birth: its fixed id (&#39;uttara_ashadha&#39;), its name (&#39;Uttara Ashadha&#39;), or its number from 1 (Ashwini) to 27 (Revati). | 
**nakshatra_pada** | **int** | Pada (quarter) of the janma nakshatra, 1 to 4. Required: nakshatra and pada together give the Moon&#39;s sign, which most of the match depends on. | 

## Example

```python
from asterwise.models.nakshatra_person_input import NakshatraPersonInput

# TODO update the JSON string below
json = "{}"
# create an instance of NakshatraPersonInput from a JSON string
nakshatra_person_input_instance = NakshatraPersonInput.from_json(json)
# print the JSON string representation of the object
print(NakshatraPersonInput.to_json())

# convert the object into a dict
nakshatra_person_input_dict = nakshatra_person_input_instance.to_dict()
# create an instance of NakshatraPersonInput from a dict
nakshatra_person_input_from_dict = NakshatraPersonInput.from_dict(nakshatra_person_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


