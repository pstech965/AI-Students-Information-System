# import re 
# from fastapi import FastAPI, HTTPException, Query

# from student_service import find_student, load_students
# from google_search import google_search
# from scrapper import scrape_website

# app= FastAPI(
#     title= "Student Information System",
#     description= "Student database with Google Search and web scraping",
#     version= "1.0.0"
# )

# @app.get("/")
# def home():
#     return{
#         "message": "Student Information System API is running",
#         "status": "success"
#     }
    
#Search student in local JSON database
# @app.get("/student")
# def get_student(
#     name: str = None,
#     roll_no: str = None
# ):
#     name = name.strip() if name else None
#     roll_no = roll_no.strip() if roll_no else None

#     if not name and not roll_no:
#         raise HTTPException(
#             status_code=400,
#             detail="Please provide student name or roll number"
#         )

#     # Automatically detect reversed inputs
#     if name and name.isdigit() and roll_no and not roll_no.isdigit():
#         name, roll_no = roll_no, name

#     student = find_student(
#         name=name,
#         roll_no=roll_no
#     )

#     if student:
#         return {
#             "status": "success",
#             "source": "local_database",
#             "data": student
#         }

#     return {
#         "status": "not_found",
#         "message": "Student not found in local database"
#     }


    
#*** Upgrade Student endpoint for searching name or title 
# @app.get("/student")
# def get_student(
#     name: str = None,
#     roll_no: str = None
# ):
#     name = name.strip() if name else None
#     roll_no = roll_no.strip() if roll_no else None

#     if not name and not roll_no:
#         raise HTTPException(
#             status_code=400,
#             detail="Please provide student name or roll number"
#         )

#     # Handle reversed inputs
#     if name and name.isdigit() and roll_no and not roll_no.isdigit():
#         name, roll_no = roll_no, name

#     students = find_student(
#         name=name,
#         roll_no=roll_no
#     )

#     if students:
#         return {
#             "status": "success",
#             "source": "local_database",
#             "total_records": len(students),
#             "data": students
#         }

#     return {
#         "status": "not_found",
#         "total_records": 0,
#         "message": "No matching student found"
#     }    
    
    
# #check weather the question mentions a student in JSON
# def find_student_in_question(question):
#     students =load_students()
    
#     question_lower = question.lower()
    
#     for student in students:
#         student_name = student["name"].lower()
#         roll_no = str(student["roll_no"])
        
#         if student_name in question_lower:
#             return student
        
#         if re.search(rf"\b{re.escape(roll_no)}\b",question):
#             return student
        
#     return None

# #extract URLs from Google Search response
# def extract_urls(text):
#     urls= re.findall(r'https?://[^\s<>"\']+',text)
    
#     cleaned_urls=[]
    
#     for url in urls:
#         url = url.rstrip(".,;:)]}")
#         if "google.com/search" not in urls:
#             if url not in cleaned_urls:
#                 cleaned_urls.append(url)
                
#     return cleaned_urls

# #Main question-answering endpoint
# @app.get("/ask")
# def ask_question(
#     question: str = Query(..., min_length=2)
# ):
#     try:
#         #Step 1: Check local database
#         student= find_student_in_question(question)
        
#         if student:
#             return{
#                 "status": "success",
#                 "source": "local_database",
#                 "question": question,
#                 "answer": student
#             }
            
         
#         #Step 2: Search using Gemini Google Search
#         search_result = google_search(question)
        
#         if not search_result or "quota_exceeded" in search_result.lower():
#             return{
#                 "status": "error",
#                 "source": "google_search",
#                 "question": question,
#                 "answer": search_result or "No search result available"
#             }  
            
#         #Step 3: Extract website URLs 
#         urls = extract_urls(search_result)

#         # Step 4: Scrape the first available website
#         scraped_data = None

#         if urls:
#             scraped_data = scrape_website(urls[0])

#         # Step 5: Return search and scraped information
#         return {
#             "status": "success",
#             "source": "google_search_and_scraper",
#             "question": question,
#             "answer": search_result,
#             "website_url": urls[0] if urls else None,
#             "scraped_data": scraped_data
#         }

#     except Exception as e:
#         raise HTTPException(
#             status_code=500,
#             detail=str(e)
#         )
              
    
# import re
# from fastapi import FastAPI, HTTPException, Query

# from student_service import (
#     find_student,
#     find_student_in_question,
#     get_requested_field
# )
# from google_search import google_search
# from scrapper import scrape_website

# app = FastAPI(
#     title="Student Information System",
#     description="Student database with Google Search and web scraping",
#     version="1.0.0"
# )


# @app.get("/")
# def home():
#     return {
#         "message": "Student Information System API is running",
#         "status": "success"
#     }


# @app.get("/student")
# def get_student(
#     name: str = None,
#     roll_no: str = None
# ):
#     name = name.strip() if name else None
#     roll_no = roll_no.strip() if roll_no else None

#     if not name and not roll_no:
#         raise HTTPException(
#             status_code=400,
#             detail="Please provide student name or roll number"
#         )

#     if name and name.isdigit() and roll_no and not roll_no.isdigit():
#         name, roll_no = roll_no, name

#     students = find_student(name=name, roll_no=roll_no)

#     if students:
#         return {
#             "status": "success",
#             "source": "local_database",
#             "total_records": len(students),
#             "data": students
#         }

#     return {
#         "status": "not_found",
#         "total_records": 0,
#         "message": "No matching student found"
#     }


# def extract_urls(text):
#     urls = re.findall(r'https?://[^\s<>"\']+', text or "")

#     cleaned_urls = []

#     for url in urls:
#         url = url.rstrip(".,;:)]}")

#         if "google.com/search" not in url and url not in cleaned_urls:
#             cleaned_urls.append(url)

#     return cleaned_urls


# def search_internet(question):
#     try:
#         search_result = google_search(question)

#     except Exception as e:
#         error_message = str(e)

#         if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
#             raise HTTPException(
#                 status_code=429,
#                 detail="Gemini API quota exceeded. Check your Google AI Studio rate limits."
#             )

#         raise HTTPException(
#             status_code=502,
#             detail=f"Google Search failed: {error_message}"
#         )

#     if not search_result:
#         raise HTTPException(
#             status_code=502,
#             detail="No search result received from Gemini."
#         )

#     urls = extract_urls(search_result)

#     scraped_data = None

#     if urls:
#         try:
#             scraped_data = scrape_website(urls[0])
#         except Exception as e:
#             scraped_data = f"Website scraping failed: {str(e)}"

#     return {
#         "status": "success",
#         "source": "google_search_and_scraper",
#         "question": question,
#         "answer": search_result,
#         "website_url": urls[0] if urls else None,
#         "scraped_data": scraped_data
#     }


# @app.get("/ask")
# def ask_question(
#     question: str = Query(..., min_length=2)
# ):
#     # STEP 1: Check local JSON database
#     student = find_student_in_question(question)

#     if student:
#         requested_field = get_requested_field(question)

#         # STEP 2: Return the requested field if available
#         if requested_field and requested_field in student:
#             return {
#                 "status": "success",
#                 "source": "local_database",
#                 "question": question,
#                 "answer": {
#                     requested_field: student[requested_field]
#                 }
#             }

#         # STEP 3: Search for public educational information
#         public_topics = [
#             "admission", "fee", "fees", "placement",
#             "ranking", "scholarship", "eligibility",
#             "syllabus", "facilities", "courses",
#             "cutoff", "entrance", "application",
#             "accreditation", "campus"
#         ]

#         if any(topic in question.lower() for topic in public_topics):
#             return search_internet(question)

#         # STEP 4: Do not search for missing private student details
#         if requested_field:
#             return {
#                 "status": "not_found",
#                 "source": "local_database",
#                 "question": question,
#                 "message": f"{requested_field} is not available in the student JSON file."
#             }

#         # If no particular field was requested, return student details
#         return {
#             "status": "success",
#             "source": "local_database",
#             "question": question,
#             "answer": student
#         }

#     # STEP 5: Student not found; use public web search
#     return search_internet(question)



import re
from fastapi import FastAPI, HTTPException, Query

from student_service import (
    find_student_in_question,
    get_requested_field
)
from google_search import google_search


app = FastAPI(
    title="Student Information System",
    description="Student database with web search, scraping and Gemini AI",
    version="2.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Student Information System API is running",
        "status": "success"
    }


# --------------------------------------------------
# STEP 1: Check whether the question is about public
# educational information
# --------------------------------------------------

PUBLIC_TOPICS = [
    "admission process",
    "admission procedure",
    "how to get admission",
    "eligibility criteria",
    "fee structure",
    "tuition fees",
    "placement statistics",
    "placement records",
    "courses offered",
    "programs offered",
    "available courses",
    "college ranking",
    "university ranking",
    "scholarship opportunities",
    "entrance examination",
    "entrance exam",
    "cutoff",
    "application process",
    "campus facilities",
    "accreditation",
    "hostel facilities"
]


def is_public_education_question(question):
    question_lower = question.lower()

    return any(
        topic in question_lower
        for topic in PUBLIC_TOPICS
    )


# --------------------------------------------------
# STEP 2: Identify questions about private student data
# --------------------------------------------------

PRIVATE_STUDENT_TOPICS = [
    "student",
    "roll number",
    "roll no",
    "email",
    "phone number",
    "contact number",
    "mobile number",
    "attendance",
    "marks",
    "grade",
    "date of birth",
    "dob",
    "home address",
    "personal details",
    "student details",
    "student record",
    "student profile"
]


def is_private_student_question(question):
    question_lower = question.lower()

    return any(
        topic in question_lower
        for topic in PRIVATE_STUDENT_TOPICS
    )


# --------------------------------------------------
# STEP 3: Search the internet using google_search.py
# --------------------------------------------------

def search_internet(question):

    try:
        search_result = google_search(question)

        if not search_result:
            raise HTTPException(
                status_code=502,
                detail="No answer received from the search service."
            )

        if search_result.startswith("Unable to retrieve information:"):
            raise HTTPException(
                status_code=502,
                detail=search_result
            )

        return {
            "status": "success",
            "source": "duckduckgo_scraper_gemini",
            "question": question,
            "answer": search_result
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Web search failed: {str(e)}"
        )


# --------------------------------------------------
# STEP 4: Get student information directly
# --------------------------------------------------

@app.get("/student")
def get_student(
    name: str = None,
    roll_no: str = None
):

    name = name.strip() if name else None
    roll_no = roll_no.strip() if roll_no else None

    if not name and not roll_no:
        raise HTTPException(
            status_code=400,
            detail="Please provide student name or roll number."
        )

    if name and name.isdigit() and roll_no and not roll_no.isdigit():
        name, roll_no = roll_no, name

    from student_service import find_student

    students = find_student(
        name=name,
        roll_no=roll_no
    )

    if students:
        return {
            "status": "success",
            "source": "local_database",
            "total_records": len(students),
            "data": students
        }

    return {
        "status": "not_found",
        "source": "local_database",
        "total_records": 0,
        "message": "No matching student found."
    }


# --------------------------------------------------
# STEP 5: Main question-answering endpoint
# --------------------------------------------------

@app.get("/ask")
def ask_question(
    question: str = Query(..., min_length=2)
):

    question = question.strip()

    # First: Check local student database
    student = find_student_in_question(question)

    # Second: If the question is about public educational
    # information, use web search even if a student was found.
    if is_public_education_question(question):
        return search_internet(question)

    # Third: If student exists, return local information
    if student:

        requested_field = get_requested_field(question)

        if requested_field:

            if requested_field in student:
                return {
                    "status": "success",
                    "source": "local_database",
                    "question": question,
                    "answer": {
                        requested_field: student[requested_field]
                    }
                }

            return {
                "status": "not_found",
                "source": "local_database",
                "question": question,
                "message": (
                    f"{requested_field} is not available "
                    "in the student JSON file."
                )
            }

        # No specific field requested: return complete record
        return {
            "status": "success",
            "source": "local_database",
            "question": question,
            "answer": student
        }

    # Fourth: Avoid searching the web for private student data
    if is_private_student_question(question):
        return {
            "status": "not_found",
            "source": "local_database",
            "question": question,
            "message": (
                "Student information was not found in the "
                "local database. Private student information "
                "will not be searched on the internet."
            )
        }

    # Fifth: General educational question goes to web search
    return search_internet(question)

