import re 
from fastapi import FastAPI, HTTPException, Query

from student_service import find_student, load_students
from google_search import google_search
from scrapper import scrape_website

app= FastAPI(
    title= "Student Information System",
    description= "Student database with Google Search and web scraping",
    version= "1.0.0"
)

@app.get("/")
def home():
    return{
        "message": "Student Information System API is running",
        "status": "success"
    }
    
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
            detail="Please provide student name or roll number"
        )

    # Handle reversed inputs
    if name and name.isdigit() and roll_no and not roll_no.isdigit():
        name, roll_no = roll_no, name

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
        "total_records": 0,
        "message": "No matching student found"
    }    
    
    
#check weather the question mentions a student in JSON
def find_student_in_question(question):
    students =load_students()
    
    question_lower = question.lower()
    
    for student in students:
        student_name = student["name"].lower()
        roll_no = str(student["roll_no"])
        
        if student_name in question_lower:
            return student
        
        if re.search(rf"\b{re.escape(roll_no)}\b",question):
            return student
        
    return None

#extract URLs from Google Search response
def extract_urls(text):
    urls= re.findall(r'https?://[^\s<>"\']+',text)
    
    cleaned_urls=[]
    
    for url in urls:
        url = url.rstrip(".,;:)]}")
        if "google.com/search" not in urls:
            if url not in cleaned_urls:
                cleaned_urls.append(url)
                
    return cleaned_urls

#Main question-answering endpoint
@app.get("/ask")
def ask_question(
    question: str = Query(..., min_length=2)
):
    try:
        #Step 1: Check local database
        student= find_student_in_question(question)
        
        if student:
            return{
                "status": "success",
                "source": "local_database",
                "question": question,
                "answer": student
            }
            
         
        #Step 2: Search using Gemini Google Search
        search_result = google_search(question)
        
        if not search_result or "quota_exceeded" in search_result.lower():
            return{
                "status": "error",
                "source": "google_search",
                "question": question,
                "answer": search_result or "No search result available"
            }  
            
        #Step 3: Extract website URLs 
        urls = extract_urls(search_result)

        # Step 4: Scrape the first available website
        scraped_data = None

        if urls:
            scraped_data = scrape_website(urls[0])

        # Step 5: Return search and scraped information
        return {
            "status": "success",
            "source": "google_search_and_scraper",
            "question": question,
            "answer": search_result,
            "website_url": urls[0] if urls else None,
            "scraped_data": scraped_data
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
              
    