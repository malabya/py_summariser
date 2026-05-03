import json

def validate_json(json_data):
    required_keys = ['title', 'seo_title', 'tags', 'meta_description']
    for key in required_keys:
        if key not in json_data:
            print(f"Error: Missing key '{key}' in JSON data.")
            return False

    # Check type of each key
    if not isinstance(json_data['title'], str):
        print("Error: 'title' should be a string.")
        return False
    if not isinstance(json_data['seo_title'], str):
        print("Error: 'seo_title' should be a string.")
        return False
    if not isinstance(json_data['tags'], list) or not all(isinstance(tag, str) for tag in json_data['tags']):
        print("Error: 'tags' should be a list of strings.")
        return False
    if not isinstance(json_data['meta_description'], str):
        print("Error: 'meta_description' should be a string.")
        return False

    if (len(json_data['tags']) > 10 or len(json_data['meta_description']) > 350):
        print("Error: 'tags' should not exceed 10 and 'meta_description' should not exceed 350 characters.")
        return False

    print("JSON data is valid.")
    return True
