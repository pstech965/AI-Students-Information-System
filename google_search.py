# import os 
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types

# load_dotenv()

# API_KEY = os.getenv("GEMINI_API_KEY")
# client = genai.Client(api_key=API_KEY)
# MODEL_NAME = "gemini-3.5-flash-lite"

# def google_search(query):
#     response =client.models.generate_content(
#         model = MODEL_NAME,
#         contents= f"Search the web reliable educational information about: {query}. Provide relevant website URLs and a concise summary.",
#         config=types.GenerateContentConfig(
#             tools=[
#                 types.Tool(
#                     google_search =types.GoogleSearch()
#                 )
#             ]
#         )
#     )
    
#     return response.text

# if __name__ == "__main__":
#     result = google_search("ABC College Indore courses")
#     print(result)
     
     
     
# **Upgraded code for searching google search with matching search data

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.6-flash"


def google_search(query):

    prompt = f"""
    You are an intelligent educational information search assistant.

    Search the web for reliable and relevant public educational
    or institutional information related to this query:

    "{query}"

    SEARCH INSTRUCTIONS:

    1. Understand partial names and keywords.
    2. If the query contains a first name, search for relevant
       results containing that name.
    3. If the query contains a last name, search for relevant
       results containing that name.
    4. If the query contains a full name, search for the full name
       and closely related results.
    5. Do not require an exact phrase match.
    6. Consider spelling variations where relevant.
    7. Prefer official college, university and educational websites.
    8. Do not invent people, institutions, facts or URLs.
    9. Do not search for or disclose private student records.

    RESPONSE FORMAT:

    1. Search Query
    2. Matching Results
    3. Relevant Information
    4. Website URLs
    5. Short Summary

    If no relevant public results are found, clearly say so.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    google_search=types.GoogleSearch()
                )
            ]
        )
    )

    return response.text


if __name__ == "__main__":

    result = google_search("Rahul")
    print(result)


     