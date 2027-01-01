# OtherPlace

Another place that a place name of the request may mean.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | Human-readable location label. Two places may have the same one. | 
**latitude** | **float** | Latitude in decimal degrees. | 
**longitude** | **float** | Longitude in decimal degrees. | 
**timezone** | **str** | IANA timezone identifier. | 

## Example

```python
from asterwise.models.other_place import OtherPlace

# TODO update the JSON string below
json = "{}"
# create an instance of OtherPlace from a JSON string
other_place_instance = OtherPlace.from_json(json)
# print the JSON string representation of the object
print(OtherPlace.to_json())

# convert the object into a dict
other_place_dict = other_place_instance.to_dict()
# create an instance of OtherPlace from a dict
other_place_from_dict = OtherPlace.from_dict(other_place_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


