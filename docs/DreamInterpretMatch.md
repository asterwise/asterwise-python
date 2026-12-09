# DreamInterpretMatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**slug** | **str** | Fixed id of the symbol found. | 
**name** | **str** | Display name of the symbol found. | 
**label** | **str** |  | [optional] 
**matched_words** | **List[str]** | The words of the text that named it (once per mention). | 
**word_position** | **int** | Index of the first matched word among the words of the text (0 &#x3D; first word). | 
**matching_situations** | [**List[ContextVariant]**](ContextVariant.md) | The symbol&#39;s situations whose words the text also uses, most shared words first. Empty when none fits; read &#x60;symbol.traditional_meaning&#x60; then. | 
**symbol** | [**DreamSymbol**](DreamSymbol.md) | The full symbol. | 

## Example

```python
from asterwise.models.dream_interpret_match import DreamInterpretMatch

# TODO update the JSON string below
json = "{}"
# create an instance of DreamInterpretMatch from a JSON string
dream_interpret_match_instance = DreamInterpretMatch.from_json(json)
# print the JSON string representation of the object
print(DreamInterpretMatch.to_json())

# convert the object into a dict
dream_interpret_match_dict = dream_interpret_match_instance.to_dict()
# create an instance of DreamInterpretMatch from a dict
dream_interpret_match_from_dict = DreamInterpretMatch.from_dict(dream_interpret_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


