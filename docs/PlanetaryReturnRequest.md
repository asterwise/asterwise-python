# PlanetaryReturnRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **str** |  | [optional] 
**name** | **str** | Person name associated with the birth record | [optional] [default to 'Chart']
**var_date** | **str** | Birth date in YYYY-MM-DD format | 
**time** | **str** |  | [optional] 
**latitude** | **float** |  | [optional] 
**longitude** | **float** |  | [optional] 
**timezone** | **str** |  | [optional] 
**utc_offset** | **str** |  | [optional] 
**ayanamsa** | **str** | Ignored on Western endpoints: positions are always tropical (no ayanamsa). Accepted so one birth object can be sent to Vedic and Western endpoints alike. | [optional] [default to 'lahiri']
**node_type** | **str** | Ignored on Western endpoints: Western answers name their nodes themselves (north_node_mean, north_node_true). Accepted so one birth object can be sent to Vedic and Western endpoints alike. | [optional] [default to 'mean']
**compact** | **bool** | Set true for a shorter answer with the same facts, made for AI and voice apps that pay for every character they read. Repeated text is said once and fixed ids that only repeat a name are left out. See https://docs.asterwise.com/reference/compact-answers/. Default: the full answer. | [optional] [default to False]
**max_orb** | **float** |  | [optional] 
**planet** | **str** | Planet name for the return chart | 
**after_date** | **str** |  | [optional] 

## Example

```python
from asterwise.models.planetary_return_request import PlanetaryReturnRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PlanetaryReturnRequest from a JSON string
planetary_return_request_instance = PlanetaryReturnRequest.from_json(json)
# print the JSON string representation of the object
print(PlanetaryReturnRequest.to_json())

# convert the object into a dict
planetary_return_request_dict = planetary_return_request_instance.to_dict()
# create an instance of PlanetaryReturnRequest from a dict
planetary_return_request_from_dict = PlanetaryReturnRequest.from_dict(planetary_return_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


