
import sys
import os
import io
import uvicorn
from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict

# Add root directory to path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Trigger reload
from backend.services.parser import parse_resume
from backend.services.career_matcher import match_careers, load_career_data
from backend.services.recommendation import create_recommendations
from backend.services.resume_feedback import improve_resume

app = FastAPI(title="Intelligent Resume Analyzer API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev, allow all. In prod, lock this down.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class AnalysisResponse(BaseModel):
    skills: List[str]
    education: List[str]
    matches: List[Dict]
    feedback: List[str]
    recommendations: Dict[str, List[str]]
    text_len: int

@app.get("/")
async def root():
    return {"message": "Intelligent Resume Analyzer API is running"}

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_resume(
    file: Optional[UploadFile] = File(None), 
    text: Optional[str] = Form(None)
):
    resume_text = ""
    
    if text:
        resume_text = text
    elif file:
        content = await file.read()
        filename = file.filename
        
        # Simple extraction logic (using PyPDF2/pdfplumber if available)
        # Replicating logic from original app.py but in a clean way
        if filename.endswith('.pdf'):
            try:
                import PyPDF2
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
                for page in pdf_reader.pages:
                    extract = page.extract_text()
                    if extract:
                        resume_text += extract + "\n"
            except Exception as e:
                # Fallback or error
                print(f"Error reading PDF: {e}")
                # Try pdfplumber
                try:
                    import pdfplumber
                    with pdfplumber.open(io.BytesIO(content)) as pdf:
                        for page in pdf.pages:
                            extract = page.extract_text()
                            if extract:
                                resume_text += extract + "\n"
                except Exception as e2:
                    raise HTTPException(status_code=400, detail=f"Could not extract text from PDF: {str(e2)}")
    
    if not resume_text or len(resume_text.strip()) < 10:
        raise HTTPException(status_code=400, detail="No valid text found in resume")

    # Run Analysis
    try:
        parsed = parse_resume(resume_text)
        skills = parsed["skills"]
        education = parsed["education"]
        
        matches = match_careers(skills, top_k=5, return_details=True)
        feedback = improve_resume(resume_text)
        
        recommendations = {}
        if matches:
            all_data_df = load_career_data()
            if not all_data_df.empty:
                # Convert DF to dict for recommendation engine
                data_dict = {}
                for _, row in all_data_df.iterrows():
                     data_dict[row['role']] = row['required_skills']
                
                # Filter data_dict to only relevant roles
                relevant_roles = [m['role'] for m in matches]
                filtered_data = {k: v for k, v in data_dict.items() if k in relevant_roles}
                
                simple_matches_format = [(m['role'], m['score']) for m in matches]
                recommendations = create_recommendations(skills, simple_matches_format, filtered_data)
        
        return AnalysisResponse(
            skills=skills,
            education=education,
            matches=matches,
            feedback=feedback,
            recommendations=recommendations,
            text_len=len(resume_text.split())
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

if __name__ == "__main__":
    uvicorn.run("backend.api:app", host="0.0.0.0", port=8000, reload=True)
