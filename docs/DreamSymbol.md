# DreamSymbol


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** |  | [optional] 
**slug** | **str** | Fixed id of the symbol (URL-safe). Never renamed, removed or reused. | 
**name** | **str** | Display name of the symbol. | 
**aliases** | **List[str]** | Other words for the same image (plurals, synonyms, older names), lower case and in English. GET /v1/dreams/symbol/{name}, the &#x60;q&#x60; search and POST /v1/dreams/interpret all accept them. | [optional] 
**category** | **str** | Symbol category: animals, nature, people, places, objects, actions, body, or abstract. | 
**traditional_meaning** | **str** |  | [optional] 
**jungian_meaning** | **str** | A Jungian (depth-psychology) reading of the image. | 
**jungian_archetype** | **str** | The Jungian archetype the image most expresses: Self, Shadow, Anima, Animus, Persona, Great Mother, Wise Old Man, Trickster or Hero. | 
**jungian_archetype_id** | **str** |  | [optional] 
**jungian_archetype_label** | **str** |  | [optional] 
**vedic_meaning** | **str** | The classical Indian dream texts&#39; reading of this image, or a statement that those texts do not name it (see &#x60;vedic_in_texts&#x60;). | 
**vedic_in_texts** | **bool** |  | [optional] 
**vedic_auspicious** | **bool** |  | [optional] 
**traditions_agree** | **str** | Whether the Western traditional reading and the Indian texts agree: &#39;agree&#39;, &#39;conflict&#39;, &#39;partial&#39;, or &#39;not_comparable&#39; when the Indian texts do not name the image. | 
**traditions_agree_label** | **str** |  | [optional] 
**emotional_tone** | **str** | Primary emotional register of the traditional reading: anxiety, transformation, auspicious, warning, grief, power, healing, clarity, confusion, or neutral. | 
**emotional_tone_label** | **str** |  | [optional] 
**themes** | **List[str]** | Keywords for the meaning, for search and grouping. | 
**context_variants** | [**List[ContextVariant]**](ContextVariant.md) | Situations in the dream and the traditional reading of each, most common first. | 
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


