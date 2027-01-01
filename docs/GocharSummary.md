# GocharSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**overview** | **str** |  | [optional] 
**favorable_count** | **int** |  | 
**unfavorable_count** | **int** |  | 
**vedha_blocked_count** | **int** |  | 
**overall_score** | **int** | A simple sum from 0 to 100, for sorting and comparing: it starts at 50, adds 10 for each favorable planet and takes off 8 for each unfavorable one and 5 for each obstructed one, adds 3 for each Ashtakavarga point above 4, and takes off 15 during Sade Sati and 10 during Chandra Ashtama. It can reach 100 while some planets still ask for effort: for one planet use transit_outlook, for the day use overview. | 
**sade_sati_active** | **bool** |  | 
**sade_sati_phase** | **str** |  | 
**sade_sati_phase_label** | **str** |  | [optional] 
**sade_sati_interpretation** | **Dict[str, object]** |  | [optional] 
**chandra_ashtama_active** | **bool** |  | 

## Example

```python
from asterwise.models.gochar_summary import GocharSummary

# TODO update the JSON string below
json = "{}"
# create an instance of GocharSummary from a JSON string
gochar_summary_instance = GocharSummary.from_json(json)
# print the JSON string representation of the object
print(GocharSummary.to_json())

# convert the object into a dict
gochar_summary_dict = gochar_summary_instance.to_dict()
# create an instance of GocharSummary from a dict
gochar_summary_from_dict = GocharSummary.from_dict(gochar_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


