# AtmakarakaRequest

Jaimini Charakarakas — extends :class:`TimedBirthInput`.  Inherits: ``name``, ``date`` (YYYY-MM-DD), ``time`` (HH:MM, required for this API), ``location`` *or* ``latitude``, ``longitude``, ``timezone``, ``ayanamsa``.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **str** |  | [optional] 
**name** | **str** | Person name associated with the birth record | [optional] [default to 'Chart']
**var_date** | **str** | Birth date in YYYY-MM-DD format | 
**time** | **str** | Birth time in HH:MM 24-hour format. Required: this endpoint has no sunrise fallback. | 
**latitude** | **float** |  | [optional] 
**longitude** | **float** |  | [optional] 
**timezone** | **str** |  | [optional] 
**utc_offset** | **str** |  | [optional] 
**ayanamsa** | **str** | Sidereal ayanamsa mode used in calculations | [optional] [default to 'lahiri']
**node_type** | **str** | Lunar node for Rahu and Ketu: \&quot;mean\&quot; (the mean node, the default) or \&quot;true\&quot; (the true, osculating node). Ketu is always exactly opposite Rahu. One value applies to every calculation in the request. | [optional] [default to 'mean']

## Example

```python
from asterwise.models.atmakaraka_request import AtmakarakaRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AtmakarakaRequest from a JSON string
atmakaraka_request_instance = AtmakarakaRequest.from_json(json)
# print the JSON string representation of the object
print(AtmakarakaRequest.to_json())

# convert the object into a dict
atmakaraka_request_dict = atmakaraka_request_instance.to_dict()
# create an instance of AtmakarakaRequest from a dict
atmakaraka_request_from_dict = AtmakarakaRequest.from_dict(atmakaraka_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


