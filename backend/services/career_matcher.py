import pandas as pd
import pickle
import os
import sys

# Add root directory to path to allow models import
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

try:
    from models.bert_model import BERTCareerScoreModel
    BERT_AVAILABLE = True
except ImportError:
    BERT_AVAILABLE = False

from models.ml_model import CareerScoreModel

# Determine base paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MODELS_DIR = os.path.join(BASE_DIR, 'models')

# Try to use BERT model, fallback to Linear Regression
USE_BERT = True  # Set to False to use Linear Regression instead

bert_model_path = os.path.join(MODELS_DIR, "bert_career_model.pkl")
linear_model_path = os.path.join(MODELS_DIR, "career_score_model.pkl")
default_data_path = os.path.join(DATA_DIR, 'career_data.csv')

if USE_BERT and BERT_AVAILABLE:
    try:
        model = BERTCareerScoreModel(model_path=bert_model_path)
        if not model.load():
            print("BERT model not found. Training new BERT model...")
            model.train()
        print("Using BERT-based model for career matching")
    except Exception as e:
        print(f"Error loading BERT model: {e}")
        print("Falling back to Linear Regression model...")
        USE_BERT = False
else:
    USE_BERT = False

if not USE_BERT:
    model = CareerScoreModel()
    try:
        with open(linear_model_path, "rb") as f:
            model.model = pickle.load(f)
    except:
        # If training is needed here, we might run into issues if we don't save to the right path
        # Assuming ml_model.py handles training but saving might be hardcoded? 
        # For now, just let it fail or assume it works if we don't trigger training often.
        print("Linear model not found or failed to load.")
        # model.train() # Uncomment if you want to support training on the fly


def load_career_data(path=None):
    """
    Load career data from CSV file.
    
    Args:
        path: Path to the CSV file (optional, defaults to data/career_data.csv)
        
    Returns:
        DataFrame with role and required_skills columns
    """
    if path is None:
        path = default_data_path

    try:
        df = pd.read_csv(path, encoding='utf-8')
        if df.empty:
            raise ValueError("CSV file is empty")
        
        # Convert required skills from text to list
        def split_skills(s):
            parts = [p.strip().lower() for p in str(s).split(',') if p.strip()]
            return parts

        df['required_skills'] = df['required_skills'].apply(split_skills)
        return df
    except FileNotFoundError:
        # Try finding it in the same directory as script if absolute fails
        if os.path.exists('career_data.csv'):
             return load_career_data('career_data.csv')
        raise FileNotFoundError(f"Career data file '{path}' not found.")
    except Exception as e:
        raise ValueError(f"Error reading career data: {e}")


def match_careers(extracted_skills, top_k=3, path=None, return_details=False):
    """
    Match user skills to career roles and calculate match scores.
    
    Args:
        extracted_skills: List of skills extracted from resume
        top_k: Number of top matches to return (default: 3)
        path: Path to career data CSV file
        return_details: If True, returns detailed matching information
        
    Returns:
        If return_details=False: List of tuples (role, match_score) sorted by score (descending)
        If return_details=True: List of dicts with detailed matching information
    """
    try:
        df = load_career_data(path)
    except Exception as e:
        print(f"Error loading career data: {e}")
        return []

    # Normalize extracted skills to lowercase
    extracted_skills_lower = [s.lower().strip() for s in extracted_skills] if extracted_skills else []
    extracted_skills_set = set(extracted_skills_lower)
    
    results = []
    for _, row in df.iterrows():
        role = row['role']
        req_skills = row['required_skills']
        req_skills_set = set(req_skills)

        # Calculate skill overlap
        matched_skills = extracted_skills_set & req_skills_set
        missing_skills = req_skills_set - extracted_skills_set
        overlap = len(matched_skills)
        total_required = len(req_skills)
        
        predicted_score = 0
        simple_percentage = 0

        if total_required > 0:
            # Predict match score using ML model (BERT or Linear Regression)
            try:
                if USE_BERT:
                    # BERT model uses skill lists directly
                    predicted_score = model.predict(extracted_skills_lower, req_skills)
                else:
                    # Linear Regression model uses counts
                    skills_user = overlap
                    skills_required = total_required
                    if hasattr(model, 'predict'):
                        predicted_score = model.predict(skills_user, skills_required)
                    else:
                        predicted_score = (overlap / total_required) * 100
                
                # Calculate simple percentage for comparison
                simple_percentage = (overlap / total_required) * 100
            except Exception as e:
                # Fallback to simple percentage calculation
                # print(f"Model prediction error: {e}")
                predicted_score = (overlap / total_required) * 100
                simple_percentage = predicted_score

            if return_details:
                # Return detailed information
                results.append({
                    'role': role,
                    'score': round(predicted_score, 2),
                    'overlap_count': overlap,
                    'total_required': total_required,
                    'matched_skills': sorted(list(matched_skills)),
                    'missing_skills': sorted(list(missing_skills)),
                    'required_skills': sorted(req_skills),
                    'simple_percentage': round(simple_percentage, 2),
                    'ml_score': round(predicted_score, 2)
                })
            else:
                # Return simple tuple for backward compatibility
                results.append((role, round(predicted_score, 2)))

    # Sort in descending order (best match first)
    if return_details:
        results.sort(key=lambda x: x['score'], reverse=True)
    else:
        results.sort(key=lambda x: x[1], reverse=True)

    return results[:top_k]
