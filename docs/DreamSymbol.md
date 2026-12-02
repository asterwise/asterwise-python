# DreamSymbol


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** |  | [optional] 
**slug** | **str** | URL-safe identifier. | 
**name** | **str** | Display name of the symbol. | 
**category** | **str** | Symbol category: animals, nature, people, places, objects, actions, body, or abstract. | 
**jungian_meaning** | **str** | Jungian/Western psychological interpretation. | 
**jungian_archetype** | **str** | Primary Jungian archetype activated by this symbol. | 
**jungian_archetype_id** | **str** |  | [optional] 
**jungian_archetype_label** | **str** |  | [optional] 
**vedic_meaning** | **str** | Classical Vedic dream tradition interpretation. | 
**vedic_auspicious** | **bool** |  | [optional] 
**traditions_agree** | **str** | Whether Jungian and Vedic traditions agree: &#39;agree&#39;, &#39;conflict&#39;, or &#39;partial&#39;. | 
**traditions_agree_label** | **str** |  | [optional] 
**emotional_tone** | **str** | Primary emotional register: anxiety, transformation, auspicious, warning, grief, power, healing, clarity, confusion, or neutral. | 
**emotional_tone_label** | **str** |  | [optional] 
**themes** | **List[str]** | Thematic keywords used for AI synthesis and search. | 
**context_variants** | [**List[ContextVariant]**](ContextVariant.md) | Alternative readings depending on dream context. | 
**related_symbols** | **List[str]** | Slugs of four related dream symbols: hand-picked links first, then the most similar symbols by category, themes and meaning. Every slug exists in the catalogue; links are reciprocal. | 

## Example

```python
from asterwise.models.dream_symbol import DreamSymbol

# TODO update the JSON string below
json = "{}"
# create an instance of DreamSymbol from a JSON string
dream_symbol_instance = DreamSymbol.from_json(json)
# print the JSON string representation of the object
print(DreamSymbol.to_json())

# convert the object into a dict
dream_symbol_dict = dream_symbol_instance.to_dict()
# create an instance of DreamSymbol from a dict
dream_symbol_from_dict = DreamSymbol.from_dict(dream_symbol_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


