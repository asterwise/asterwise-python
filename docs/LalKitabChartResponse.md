# LalKitabChartResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_type** | **str** | Lunar node used for Rahu and Ketu in this answer: \&quot;mean\&quot; or \&quot;true\&quot; (the request&#39;s node_type). | [optional] [default to 'mean']
**system** | **str** |  | 
**ayanamsa** | **str** |  | 
**birth_time_provided** | **bool** | False when no birth time was given: a sunrise chart is used, so the lagna and every house are approximate. | [optional] [default to True]
**ascendant** | [**LalKitabAscendant**](LalKitabAscendant.md) |  | 
**planets** | **Dict[str, Optional[Dict[str, object]]]** | Each planet&#39;s Lal Kitab placement and state. &#x60;reference&#x60; holds the book&#39;s reference tables (Ch.14 of the Goswami-Vashisth translation): &#x60;general&#x60; (deity, profession, quality, metal or gem, animal, tree and more; Mars takes its negative column when malefic) and &#x60;in_house&#x60; (the &#x60;articles&#x60;, &#x60;relatives&#x60; and &#x60;professions&#x60; of the planet in its house). Health, sexual, death, caste and religion items are left out. | 
**houses** | **Dict[str, Optional[Dict[str, object]]]** | The 12 Lal Kitab houses. &#x60;reference&#x60; holds what the book&#39;s tables give for the house (inner and physical strength, place, direction, animals, worldly relations, type of dwelling and more). | 
**artificial_planets** | **List[Optional[Dict[str, object]]]** | Two planets in one house that act together as a third (artificial, or masnui, planet): &#x60;planets&#x60;, &#x60;acts_as&#x60; and &#x60;artificial_form&#x60;. | [optional] 
**blank_mercury** | **Dict[str, object]** |  | [optional] 
**eclipses** | **List[Optional[Dict[str, object]]]** | Sun with Rahu (solar eclipse) or Moon with Ketu (lunar eclipse) in one house. Each takes 3 years off that planet&#39;s age. | [optional] 
**special_effects** | **List[Optional[Dict[str, object]]]** | A planet in a given house that makes another planet exalted, ruined or eclipsed wherever that one sits (Lal Kitab 1952 table): &#x60;planet&#x60;, &#x60;house&#x60;, &#x60;target_planet&#x60;, &#x60;special_effect&#x60;. | [optional] 
**verse_effects** | **List[Optional[Dict[str, object]]]** | Lal Kitab 1952 verse (pp.180-181) for planets in one house: Sun with Saturn quarrels with the Moon and Venus; Jupiter ends, and the Moon makes friends of, the enmity of planets with it. &#x60;verse_effect&#x60;, &#x60;house&#x60;, &#x60;planets&#x60;, &#x60;target_planets&#x60;, &#x60;text&#x60;. | [optional] 
**combination_items** | **List[Optional[Dict[str, object]]]** | Lal Kitab reference table (1952 book, Goswami-Vashisth translation Ch.14): items that belong to two planets in one house (&#x60;planets&#x60;, &#x60;house&#x60;, &#x60;items&#x60;). | [optional] 
**house_1_strength** | **List[Optional[Dict[str, object]]]** | Lal Kitab 1952 p.59 table: for a planet in house 1, the strength of each other planet measured against it (&#x60;others&#x60;: &#x60;planet&#x60;, &#x60;strength&#x60; as in the book, &#x60;value&#x60;, &#x60;strength_scope&#x60;; &#x60;strength_scope&#x60; mars_bad means the book&#39;s &#39;Mars bad&#39;), with the book&#39;s &#x60;note&#x60;. | [optional] 
**confrontations** | **List[Optional[Dict[str, object]]]** | Bil-muqabil: two planets that are friends of each other while an &#x60;enemy&#x60; of one of them (&#x60;root_of&#x60;) sits in that planet&#39;s own, exaltation, debilitation or pakka house (&#x60;house&#x60;). | [optional] 
**mind_and_conduct** | **Dict[str, bool]** | Lal Kitab 1952 p.91: &#x60;perception_and_conduct_excellent&#x60; when houses 2, 6 and 12 all hold a planet; &#x60;intellect_excellent&#x60; when houses 2 and 8 both hold one and no enemy of house 8&#39;s planets sits in 11. | [optional] 
**multipliers** | **List[Optional[Dict[str, object]]]** | Rahu or Ketu in house 3, 5, 9 or 11: &#x60;times&#x60; is 1 alone and 11 with Saturn beside it; Ketu in 11 is 11 times good when neither the Moon nor Jupiter is in house 5 (Lal Kitab 1952 pp.80, 86). | [optional] 
**aspects** | **List[Optional[Dict[str, object]]]** | Lal Kitab aspects that land on a planet (1952 pp.102-104): only an earlier house looks at a later one (1-&gt;7 and 4-&gt;10 100%, 3-&gt;9, 3-&gt;11 and 5-&gt;9 50%, 6-&gt;12 and 8-&gt;2 25%; Saturn in 6 also looks back at 2). &#x60;aspect_effect&#x60; is improves (a friend) or spoils (an enemy). | [optional] 
**house_relations** | **List[Optional[Dict[str, object]]]** | Occupied houses that stand in a relation to another occupied house in the Lal Kitab 1952 p.112 table (mutual help, general condition, confrontation, foundation, deception, shared wall, sudden strike). | [optional] 
**final_judge** | **Dict[str, object]** |  | [optional] 
**chart_types** | **Dict[str, object]** | Lal Kitab chart types (1952 p.226 Farman 14, pp.43, 48-49, 227): &#x60;blind&#x60;, &#x60;half_blind&#x60;, &#x60;adult&#x60;, &#x60;minor&#x60;, &#x60;pious&#x60;, &#x60;jupiter_with_venus&#x60;; for a minor chart, &#x60;minor_age_houses&#x60; gives the helping house for each year of age 1-12. &#x60;notes&#x60; gives the book&#39;s text for each type that applies (pp.226-227). | [optional] 
**birth_day_planet** | **Dict[str, object]** |  | [optional] 
**moon_chart** | **Dict[str, int]** |  | [optional] 
**rin_analysis** | **Dict[str, object]** |  | 
**sources** | **List[str]** |  | 

## Example

```python
from asterwise.models.lal_kitab_chart_response import LalKitabChartResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LalKitabChartResponse from a JSON string
lal_kitab_chart_response_instance = LalKitabChartResponse.from_json(json)
# print the JSON string representation of the object
print(LalKitabChartResponse.to_json())

# convert the object into a dict
lal_kitab_chart_response_dict = lal_kitab_chart_response_instance.to_dict()
# create an instance of LalKitabChartResponse from a dict
lal_kitab_chart_response_from_dict = LalKitabChartResponse.from_dict(lal_kitab_chart_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


