import json

def validate_response_content(json_data):
    required_keys = ['title', 'seo_title', 'tags', 'meta_description']
    for key in required_keys:
        if key not in json_data:
            return (False, f"Missing key '{key}' in JSON data.")

    # Check type of each key
    if not isinstance(json_data['title'], str):
        return (False, "'title' should be a string.")
    if not isinstance(json_data['seo_title'], str):
        return (False, "'seo_title' should be a string.")
    if not isinstance(json_data['tags'], list) or not all(isinstance(tag, str) for tag in json_data['tags']):
        return (False, "'tags' should be a list of strings.")
    if not isinstance(json_data['meta_description'], str):
        return (False, "'meta_description' should be a string.")
    if(len(json_data['title']) == 0):
        return (False, "'title' should not be empty.")
    if(len(json_data['seo_title']) == 0):
        return (False, "'seo_title' should not be empty.")
    if(len(json_data['meta_description']) == 0):
        return (False, "'meta_description' should not be empty.")
    if(len(json_data['tags']) == 0):
        return (False, "'tags' should not be empty.")
    if (len(json_data['tags']) > 10 or len(json_data['meta_description']) > 350):
        return (False, "'tags' should not exceed 10 and 'meta_description' should not exceed 350 characters.")

    return (True, None)
