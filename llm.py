from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize(input):
    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL"),
            response_format={"type": "json_object"},
            messages=[
                {"role": "system",
                    "content": "You are a helpful assistant. You must always output the result in a     JSON format which is valid."
                               "The JSON should have the keys - 'title', 'seo_title', 'tags' and 'meta_description'. The value of 'title' should be a string which is the title of the content. The value of 'seo_title' should be a string which is the seo title of the content. The value of 'tags' should be an array of strings which are the keywords related to the content. The value of 'meta_description' should be a string which is the summary of the content. "
                               "The meta_description should be concise and clear to understand and should NOT exceed 350 characters. The title should be catchy for an audience with an interest in the content. The tags should be relevant to the content and should NOT exceed 10."},
                {"role": "user", "content": input}
            ]
        )
    except Exception as e:
        return (None, f"Error during API call: {e}")

    try:
        return (json.loads(response.choices[0].message.content), None)
    except json.JSONDecodeError as e:
        return (None, f"Error decoding JSON response: {e}")
