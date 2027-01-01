# NatalResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_type** | **str** | Lunar node used for Rahu and Ketu in this answer: \&quot;mean\&quot; or \&quot;true\&quot; (the request&#39;s node_type). | [optional] [default to 'mean']
**planets** | [**List[PlanetPosition]**](PlanetPosition.md) | Computed planetary positions | 
**houses** | [**List[HouseData]**](HouseData.md) | Computed house cusp placements | 
**ascendant** | **float** | Ascendant longitude in degrees | 
**ascendant_sign** | **str** | Ascendant sign name | 
**ascendant_sign_id** | **str** |  | [optional] 
**ascendant_sign_label** | **str** |  | [optional] 
**ascendant_degree_in_sign** | **float** |  | [optional] 
**ascendant_sign_lord** | **str** |  | [optional] 
**ascendant_sign_lord_id** | **str** |  | [optional] 
**ascendant_sign_lord_label** | **str** |  | [optional] 
**ascendant_nakshatra** | **str** |  | [optional] 
**ascendant_nakshatra_id** | **str** |  | [optional] 
**ascendant_nakshatra_label** | **str** |  | [optional] 
**ascendant_nakshatra_pada** | **int** |  | [optional] 
**ascendant_nakshatra_lord** | **str** |  | [optional] 
**ascendant_nakshatra_lord_id** | **str** |  | [optional] 
**ascendant_nakshatra_lord_label** | **str** |  | [optional] 
**ayanamsa_value** | **float** | Numerical ayanamsa value used in calculations | 
**ayanamsa_used** | **str** | Ayanamsa mode used for the chart | 
**birth_moment** | [**BirthMoment**](BirthMoment.md) |  | [optional] 
**birth_time_provided** | **bool** | Whether a precise birth time was provided. False when birth time was not supplied or treated as unknown — calculations using this field will have lagna-dependent accuracy limits. | [optional] [default to True]
**interpretation** | **List[Dict[str, object]]** |  | [optional] 
**interpretation_note** | **str** |  | [optional] 
**ascendant_sign_interpretation** | **Dict[str, object]** |  | [optional] 
**moon_sign** | **str** |  | [optional] 
**moon_sign_id** | **str** |  | [optional] 
**moon_sign_label** | **str** |  | [optional] 
**moon_nakshatra** | **str** |  | [optional] 
**moon_nakshatra_id** | **str** |  | [optional] 
**moon_nakshatra_label** | **str** |  | [optional] 
**moon_sign_interpretation** | **Dict[str, object]** |  | [optional] 
**moon_nakshatra_interpretation** | **Dict[str, object]** |  | [optional] 
**avakahada** | **Dict[str, object]** |  | [optional] 
**bhava_madhya** | [**List[BhavaMadhyaEntry]**](BhavaMadhyaEntry.md) |  | [optional] 
**bhava_sandhi** | [**List[BhavaMadhyaEntry]**](BhavaMadhyaEntry.md) |  | [optional] 
**graha_drishti** | **Dict[str, Dict[str, int]]** |  | [optional] 
**rashi_drishti** | [**List[RashiDrishtiEntry]**](RashiDrishtiEntry.md) |  | [optional] 
**arudha_padas** | **Dict[str, Optional[Dict[str, object]]]** |  | [optional] 
**upapada_lagna** | [**UpapadaLagna**](UpapadaLagna.md) |  | [optional] 
**ascendant_tropical_longitude** | **float** |  | [optional] 
**ascendant_tropical_sign** | **str** |  | [optional] 
**ascendant_tropical_sign_id** | **str** |  | [optional] 
**ascendant_tropical_sign_label** | **str** |  | [optional] 
**ascendant_tropical_sign_index** | **int** |  | [optional] 
**moon_tropical_sign** | **str** |  | [optional] 
**moon_tropical_sign_id** | **str** |  | [optional] 
**moon_tropical_sign_label** | **str** |  | [optional] 

## Example

```python
from asterwise.models.natal_response import NatalResponse

# TODO update the JSON string below
json = "{}"
# create an instance of NatalResponse from a JSON string
natal_response_instance = NatalResponse.from_json(json)
# print the JSON string representation of the object
print(NatalResponse.to_json())

# convert the object into a dict
natal_response_dict = natal_response_instance.to_dict()
# create an instance of NatalResponse from a dict
natal_response_from_dict = NatalResponse.from_dict(natal_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


