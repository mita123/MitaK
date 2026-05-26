import requests
import json

response = requests.get('https://www.ndosiautomation.co.za/APIDEV/groups')

print(response)
print(response.json())
print('Response from API')

print()
print(f'Status code is {response.status_code}')  # 200, 404, etc.


def save_to_file(data, filename="APIResponse.json"):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        print(f"Successfully saved to {filename}")

    except Exception as e:
        print(f"Error saving file: {e}")


# Convert API response to JSON
groups_response = response.json()

# Save API response to file
save_to_file(groups_response)

# Get data list
my_list = groups_response["data"]

group_name = input("\nEnter group name: ")

try:
    # Find matching group
    selected_group = next(
        group for group in my_list
        if group["Name"].lower() == group_name.lower()
    )

    print(f"Group ID is: {selected_group['Id']}")
    print(f"Group Name is: {selected_group['Name']}")

except StopIteration:
    print("Group not found.")

except Exception as e:
    print(f"Error: {e}")