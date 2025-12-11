"""Learning path recommendation module."""
from typing import List, Dict, Tuple


def generate_learning_path(skills: List[str], required: List[str]) -> List[str]:
    """
    Generate learning path based on missing skills.
    
    Args:
        skills: Skills the user currently has
        required: Skills required for a role
        
    Returns:
        List of learning path recommendations
    """
    if not required:
        return ["No specific requirements listed for this role."]
    
    # Normalize to lowercase for comparison
    skills_lower = [s.lower().strip() for s in skills]
    required_lower = [r.lower().strip() for r in required]
    
    missing = list(set(required_lower) - set(skills_lower))
    
    learning_path = []
    for skill in missing:
        learning_path.append(
            f"Learn {skill.title()} - Search YouTube / Coursera courses"
        )

    if not learning_path:
        return ["You meet all requirements! Continue building projects."]
    
    return learning_path


def create_recommendations(
    skills: List[str],
    matched_roles: List[Tuple[str, float]],
    all_career_data: Dict[str, List[str]]
) -> Dict[str, List[str]]:
    """
    Create learning recommendations for matched career roles.
    
    Args:
        skills: User's current skills
        matched_roles: List of (role, score) tuples
        all_career_data: Dictionary mapping roles to required skills
        
    Returns:
        Dictionary mapping roles to learning path recommendations
    """
    recommendations = {}

    for role, score in matched_roles:
        if role in all_career_data:
            required_skills = all_career_data[role]
            recommendations[role] = generate_learning_path(skills, required_skills)
        else:
            recommendations[role] = [
                f"No skill requirements found for {role}."
            ]

    return recommendations
