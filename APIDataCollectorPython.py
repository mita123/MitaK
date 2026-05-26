import requests
import json


response = requests.get('https://www.ndosiautomation.co.za/API/groups')
print(response)

print(response.json())
print('response from API')

print()
print (f'staus code is {response.status_code}')#will give you the status code ie 200 ok ,404 error etc

def save_to_file(data,filename="APIResponse.json"):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # Use indent for a human-readable "pretty-printed" file
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Successfully saved to {'APIResponse.json'}")
    except Exception as e:
        print(f"Error saving file: {e}")

#with open ('APIResponse.json', 'w') as file:
 #   file.write(response.text)
