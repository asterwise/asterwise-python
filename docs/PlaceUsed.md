# PlaceUsed

The place a chart was made for, when the request named it instead of sending coordinates.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | Human-readable location label. | 
**city** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**latitude** | **float** | Latitude in decimal degrees. | 
**longitude** | **float** | Longitude in decimal degrees. | 
**timezone** | **str** | The timezone used: an IANA identifier, or the &#x60;utc_offset&#x60; of the request. | 
**place_id** | **str** | Our id for the place: &#39;gn:&lt;GeoNames id&gt;&#39; or &#39;osm:&lt;OpenStreetMap id&gt;&#39;. Stable between data refreshes for the same source record. | 
**query** | **str** | The place name as sent in the request. | 
**match** | **str** |  | [optional] 
**other_matches** | [**List[OtherPlace]**](OtherPlace.md) | The other places the name may mean, best match first. Empty when there is none. To use one, send its latitude, longitude and timezone instead of the place name. | 
**tip** | **str** |  | [optional] 
**attribution** | **str** |  | [optional] 

## Example

```python
from asterwise.models.place_used import PlaceUsed

# TODO update the JSON string below
json = "{}"
# create an instance of PlaceUsed from a JSON string
place_used_instance = PlaceUsed.from_json(json)
# print the JSON string representation of the object
print(PlaceUsed.to_json())

# convert the object into a dict
place_used_dict = place_used_instance.to_dict()
# create an instance of PlaceUsed from a dict
place_used_from_dict = PlaceUsed.from_dict(place_used_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


