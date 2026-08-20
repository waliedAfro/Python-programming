"""
json Module (Data Exchange)
Converts Python dictionaries and lists into JSON text and vice versa.
"""

import json

data = {"user": "Murad", "active": True, "roles": ["admin", "editor"]}

# Convert Python dict to JSON string
json_string = json.dumps(data, indent=2)
print(json_string)


# Convert JSON string back to Python dict
parsed_data = json.loads(json_string)
print(parsed_data)


# Read and write directly to files
with open("user_config.json", "w") as f:
    json.dump(data, f, indent=2)