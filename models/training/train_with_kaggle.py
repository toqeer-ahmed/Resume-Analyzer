import pandas as pd
import numpy as np
import ast
from bert_model import BERTCareerScoreModel

# CONFIGURATION
# ---------------------------------------------------------
# Replace this with the actual path to your Kaggle CSV inside the archive folder
KAGGLE_CSV_PATH = 'archive/your_kaggle_file.csv' 
# Replace these with the actual column names in your Kaggle CSV
JOB_TITLE_COL = 'Job Title'
SKILLS_COL = 'Key Skills' 
# ---------------------------------------------------------

def clean_skills(skill_str):
    """
    Parses skill strings from CSV. 
    Handles formats like: "['Java', 'Python']" or "Java|Python" or "Java, Python"
    """
    if pd.isna(skill_str):
        return []
    
    skill_str = str(skill_str).strip()
    
    try:
        # Try processing as a list string "['a', 'b']"
        if skill_str.startswith('[') and skill_str.endswith(']'):
            return ast.literal_eval(skill_str)
    except:
        pass
    
    # Try splitting by pipe | (common in some datasets)
    if '|' in skill_str:
        return [s.strip() for s in skill_str.split('|') if s.strip()]
    
    # Default split by comma
    return [s.strip() for s in skill_str.split(',') if s.strip()]

def prepare_kaggle_training_data(df):
    """
    Generates training data from real job postings.
    Returns: List of tuples (user_skills, required_skills, target_score)
    """
    training_data = []
    print(f"Processing {len(df)} job postings from Kaggle dataset...")
    
    for index, row in df.iterrows():
        required_skills = clean_skills(row[SKILLS_COL])
        
        # Skip if no skills found for this job
        if not required_skills or len(required_skills) < 2:
            continue
            
        # --- GENERATE TRAINING SCENARIOS FOR THIS REAL JOB ---
        
        # Scenario 1: The "Perfect Candidate" (100% match)
        # We simulate a user who has exactly these skills
        training_data.append((required_skills, required_skills, 100.0))
        
        # Scenario 2: The "Good Candidate" (Missing 1-2 skills)
        if len(required_skills) > 2:
            subset_skills = required_skills[:-2] # Remove last 2
            # Score logic: simple percentage
            score = (len(subset_skills) / len(required_skills)) * 100
            training_data.append((subset_skills, required_skills, score))
            
        # Scenario 3: The "Weak Candidate" (Has only 1 relevant skill + random noise)
        if len(required_skills) > 0:
            weak_skills = [required_skills[0], "RandomSkill_A", "RandomSkill_B"]
            # Score should be low, roughly 1/Total
            score = (1 / len(required_skills)) * 100
            training_data.append((weak_skills, required_skills, score))

    return training_data

def train_model():
    print("Loading Kaggle dataset...")
    try:
        df = pd.read_csv(KAGGLE_CSV_PATH)
        
        # Quick check to ensure columns exist
        if SKILLS_COL not in df.columns:
            print(f"Error: Column '{SKILLS_COL}' not found. Available columns: {df.columns.tolist()}")
            return
            
        # 1. Prepare Data
        custom_training_data = prepare_kaggle_training_data(df)
        print(f"Generated {len(custom_training_data)} training examples from real data.")
        
        # 2. Initialize Model
        model = BERTCareerScoreModel()
        
        # 3. Train with Custom Data (Overrides the synthetic generator)
        model.train(training_data=custom_training_data)
        
        print("\nModel successfully retrained with Kaggle data!")
        
    except FileNotFoundError:
        print(f"Error: Could not find file at {KAGGLE_CSV_PATH}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    train_model()