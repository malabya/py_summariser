from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()


def summarize(input):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL"),
            response_format={"type": "json_object"},
            messages=[
                {"role": "system",
                    "content": "You are a helpful assistant. You must always output the result in a     JSON format which is valid."
                               "The JSON should have the keys - 'title', 'seo_title', 'tags' and 'meta_description'. The value of 'title' should be a string which is the title of the content. The value of 'seo_title' should be a string which is the seo title of the content. The value of 'tags' should be an array of strings which are the keywords related to the content. The value of 'meta_description' should be a string which is the summary of the content. "
                               "The summary should be concise and clear to understand and should exceed 350 characters. The title should be catchy for an audience with an interest in the content. The tags should be relevant to the content and should exceed 10."},
                {"role": "user", "content": input}
            ]
        )
    except Exception as e:
        print(
            f"An error occurred while communicating with the OpenAI API: {e}")
        return None

    data = json.loads(response.choices[0].message.content)
    if not validate_json(data):
        print("Error: The JSON data returned from the API is invalid.")
        return None
    return data


def write_json_to_file(json_data, file_path):
    try:
        with open(file_path, 'w') as json_file:
            json.dump(json_data, json_file, indent=4)
        print(f"JSON data successfully written to {file_path}")
    except Exception as e:
        print(f"An error occurred while writing JSON to file: {e}")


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

    if (len(json_data['tags']) != 10 or len(json_data['meta_description']) > 350):
        print("Error: 'tags' should not exceed 10 and 'meta_description' should not exceed 350 characters.")
        return False

    print("JSON data is valid.")
    return True
