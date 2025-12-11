"""Main entry point for the intelligent resume analyzer."""
import sys
from typing import Dict, List, Tuple

import sys
import os

# Add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.services.parser import parse_resume
from backend.services.career_matcher import match_careers, load_career_data
from backend.services.recommendation import create_recommendations
from backend.services.resume_feedback import improve_resume


def convert_csv_to_dict() -> Dict[str, List[str]]:
    """
    Convert career data CSV to dictionary format.
    
    Returns:
        Dictionary mapping role names to required skills lists
    """
    try:
        df = load_career_data()
        data = {}
        for _, row in df.iterrows():
            data[row["role"]] = row["required_skills"]
        return data
    except Exception as e:
        print(f"Error loading career data: {e}")
        return {}


def main() -> None:
    """Main function to run the resume analyzer."""
    try:
        print("Paste your resume text below:")
        resume_text = input("> ").strip()

        if not resume_text:
            print("Error: Resume text cannot be empty.")
            return

        # Step 1: Parse resume
        parsed = parse_resume(resume_text)
        skills = parsed["skills"]

        if not skills:
            print("\nWarning: No skills detected in resume.")
        else:
            print("\nExtracted Skills:", skills)

        # Step 2: Career matching
        matched_roles = match_careers(skills)
        if matched_roles:
            print("\nTop Career Matches:")
            for role, score in matched_roles:
                print(f"- {role} (Match Score: {score})")
        else:
            print("\nNo career matches found.")

        # Step 3: Recommendations
        all_data = convert_csv_to_dict()
        if all_data:
            recommendations = create_recommendations(skills, matched_roles, all_data)
            print("\nLearning Path Suggestions:")
            for role, paths in recommendations.items():
                print(f"\nFor {role}:")
                for p in paths:
                    print(" -", p)
        else:
            print("\nUnable to generate recommendations (career data not available).")

        # Step 4: Resume feedback
        feedback = improve_resume(resume_text)
        print("\nResume Improvement Suggestions:")
        for f in feedback:
            print(" -", f)

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
