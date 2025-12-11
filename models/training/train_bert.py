"""Script to train and test the BERT model."""
import sys
import os

# Add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from models.bert_model import BERTCareerScoreModel
from backend.services.career_matcher import match_careers

def main():
    print("=" * 60)
    print("BERT MODEL TRAINING AND TESTING")
    print("=" * 60)
    
    # Train the model
    print("\n1. Training BERT model...")
    model_path = os.path.join(os.path.dirname(__file__), '../bert_career_model.pkl')
    model = BERTCareerScoreModel(model_path=model_path)
    model.train()
    
    print("\n" + "=" * 60)
    print("2. Testing BERT Model Predictions")
    print("=" * 60)
    
    # Test cases
    test_cases = [
        {
            "name": "Web Developer Match",
            "user_skills": ["html", "css", "javascript", "react"],
            "required_skills": ["html", "css", "javascript", "frontend"]
        },
        {
            "name": "Backend Developer Match",
            "user_skills": ["python", "django", "sql", "api"],
            "required_skills": ["python", "django", "api", "databases"]
        },
        {
            "name": "Data Analyst Match",
            "user_skills": ["python", "excel", "sql", "data analysis"],
            "required_skills": ["python", "excel", "statistics", "data analysis"]
        },
        {
            "name": "Partial Match",
            "user_skills": ["python", "java"],
            "required_skills": ["python", "django", "api", "databases", "sql"]
        }
    ]
    
    for test in test_cases:
        print(f"\n{test['name']}:")
        print(f"  User Skills: {test['user_skills']}")
        print(f"  Required Skills: {test['required_skills']}")
        score = model.predict(test['user_skills'], test['required_skills'])
        overlap = len(set(test['user_skills']) & set(test['required_skills']))
        total = len(test['required_skills'])
        simple_pct = (overlap / total) * 100 if total > 0 else 0
        print(f"  BERT Score: {score:.2f}%")
        print(f"  Simple Percentage: {simple_pct:.2f}% ({overlap}/{total} skills)")
    
    print("\n" + "=" * 60)
    print("3. Testing with Career Matcher")
    print("=" * 60)
    
    sample_skills = ["python", "django", "sql", "html", "css", "javascript", "api"]
    matches = match_careers(sample_skills, top_k=3, return_details=True)
    
    print(f"\nTop 3 Career Matches for skills: {sample_skills}")
    for match in matches:
        print(f"\n  {match['role']}: {match['score']:.2f}%")
        print(f"    Matched: {match['matched_skills']}")
        print(f"    Missing: {match['missing_skills']}")
    
    print("\n" + "=" * 60)
    print("BERT Model Training and Testing Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

