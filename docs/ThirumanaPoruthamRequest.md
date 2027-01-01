# ThirumanaPoruthamRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**person1** | [**BirthInput**](BirthInput.md) or [**NakshatraPersonInput**](NakshatraPersonInput.md) | Groom (boy) birth details. In Tamil Thirumana Porutham, person1 is the groom. Send birth details, or &#x60;nakshatra&#x60; and &#x60;nakshatra_pada&#x60; when the birth time is not known. The two people can be sent in different ways; birth details are used when both are given. | 
**person2** | [**BirthInput**](BirthInput.md) or [**NakshatraPersonInput**](NakshatraPersonInput.md) | Bride (girl) birth details. In Tamil Thirumana Porutham, person2 is the bride. Send birth details, or &#x60;nakshatra&#x60; and &#x60;nakshatra_pada&#x60; when the birth time is not known. The two people can be sent in different ways; birth details are used when both are given. | 

## Example

```python
from asterwise.models.thirumana_porutham_request import ThirumanaPoruthamRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ThirumanaPoruthamRequest from a JSON string
thirumana_porutham_request_instance = ThirumanaPoruthamRequest.from_json(json)
# print the JSON string representation of the object
print(ThirumanaPoruthamRequest.to_json())

# convert the object into a dict
thirumana_porutham_request_dict = thirumana_porutham_request_instance.to_dict()
# create an instance of ThirumanaPoruthamRequest from a dict
thirumana_porutham_request_from_dict = ThirumanaPoruthamRequest.from_dict(thirumana_porutham_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


