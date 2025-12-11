import sys
import os
import pickle

# Force immediate output
sys.stdout.reconfigure(line_buffering=True)

print("--- DIAGNOSTIC SCRIPT STARTED ---")

# 1. Check for the specific pickle file
target_file = 'category_word_frequencies.pkl'
paths_to_check = [target_file, os.path.join('archive', target_file)]

found_path = None
for p in paths_to_check:
    if os.path.exists(p):
        found_path = p
        print(f"[OK] Found data file at: {p}")
        break

if not found_path:
    print(f"[ERROR] Could not find {target_file}")
    print(f"Current folder is: {os.getcwd()}")
    print(f"Files in this folder: {os.listdir('.')}")
    if os.path.exists('archive'):
        print(f"Files in archive folder: {os.listdir('archive')}")
    sys.exit(1)

# 2. Try loading the data
print("[INFO] Attempting to load pickle data...")
try:
    with open(found_path, 'rb') as f:
        data = pickle.load(f)
    print(f"[OK] Pickle loaded successfully. Type is: {type(data)}")
except Exception as e:
    print(f"[ERROR] Failed to load pickle: {e}")
    sys.exit(1)

# 3. Import the BERT model
print("[INFO] Importing BERT model (this might take 5-10 seconds)...")
try:
    from bert_model import BERTCareerScoreModel
    print("[OK] BERT model imported.")
except ImportError as e:
    print(f"[ERROR] Missing library: {e}")
    sys.exit(1)

# 4. Generate Training Data
print("[INFO] Generating training data...")
training_data = []

if isinstance(data, dict):
    # If the pickle is {Category: {word: freq}} or {Category: [words]}
    for cat, val in data.items():
        skills = []
        if isinstance(val, dict):
            # Take top 20 skills by frequency
            skills = [k for k, v in sorted(val.items(), key=lambda x: x[1], reverse=True)][:20]
        elif isinstance(val, list):
            skills = val[:20]
        
        if skills:
            training_data.append((skills, skills, 100.0))
            if len(skills) > 5:
                training_data.append((skills[:5], skills, 50.0))

print(f"[INFO] Generated {len(training_data)} training samples.")

if not training_data:
    print("[ERROR] No training data generated. The pickle structure might be different than expected.")
    sys.exit(1)

# 5. Train
print("[INFO] Starting training...")
model = BERTCareerScoreModel()
model.train(training_data=training_data)
print("\n[SUCCESS] Model trained and saved!")