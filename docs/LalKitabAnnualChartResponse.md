# LalKitabAnnualChartResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_type** | **str** | Lunar node used for Rahu and Ketu in this answer: \&quot;mean\&quot; or \&quot;true\&quot; (the request&#39;s node_type). | [optional] [default to 'mean']
**system** | **str** |  | 
**ayanamsa** | **str** |  | 
**birth_time_provided** | **bool** | False when no birth time was given: a sunrise chart is used, so every house is approximate. | [optional] [default to True]
**age** | **int** | The year of life of this annual chart. | 
**ascendant** | [**LalKitabAscendant**](LalKitabAscendant.md) |  | 
**planets** | **Dict[str, Optional[Dict[str, object]]]** | Each planet&#39;s &#x60;natal_house&#x60; and &#x60;annual_house&#x60; (1952 table pp.222-225), when it acts (&#x60;masa&#x60; for a house occupied at birth, else &#x60;month_from_birthday&#x60;), and the intermediary planets of the three 4-month parts of its year (&#x60;four_month_parts&#x60;). | 
**houses** | **Dict[str, Optional[Dict[str, object]]]** | The 12 houses of the annual chart with their occupants and whether the house was occupied at birth. | 
**effect_month** | **int** | Month from the birthday in which the year&#39;s real effect comes: the Sun&#39;s house in the annual chart (1952 p.220). | 
**deceit_planets** | **List[str]** | Planet(s) of deceit for this year (1952 pp.147-149): their effect is doubled, good or bad. | 
**deceit_planet_ids** | **List[str]** |  | [optional] 
**deceit_planet_labels** | **List[str]** |  | [optional] 
**house_10_returning** | **List[str]** | Planets of birth house 10 that are in house 10 again this year: also planets of deceit (1952 p.149). | [optional] 
**house_10_returning_ids** | **List[str]** |  | [optional] 
**house_10_returning_labels** | **List[str]** |  | [optional] 
**grace_days** | **Dict[str, object]** | Lal Kitab 1952 p.36: a bad planet&#39;s effect can last up to 40 days after this year ends and a good one&#39;s can start up to 40 days before it begins. Dates of the year (&#x60;year_from&#x60;, &#x60;year_to&#x60; &#x3D; last day), &#x60;good_effects_may_start&#x60; (null in year 1), &#x60;bad_effects_may_last_until&#x60;, and the remedy period in days. | 
**cycle** | **Dict[str, object]** | The 35-year cycle (1952 pp.39-40, p.215): the &#x60;planet&#x60; ruling this year, the &#x60;sub_periods&#x60; of its round that fall in this year (planet and months from the birthday), and the &#x60;round&#x60; (1-4). | 
**sources** | **List[str]** |  | 

## Example

```python
from asterwise.models.lal_kitab_annual_chart_response import LalKitabAnnualChartResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LalKitabAnnualChartResponse from a JSON string
lal_kitab_annual_chart_response_instance = LalKitabAnnualChartResponse.from_json(json)
# print the JSON string representation of the object
print(LalKitabAnnualChartResponse.to_json())

# convert the object into a dict
lal_kitab_annual_chart_response_dict = lal_kitab_annual_chart_response_instance.to_dict()
# create an instance of LalKitabAnnualChartResponse from a dict
lal_kitab_annual_chart_response_from_dict = LalKitabAnnualChartResponse.from_dict(lal_kitab_annual_chart_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


