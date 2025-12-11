"""Resume feedback and improvement suggestions module."""
from typing import List


def improve_resume(text: str) -> List[str]:
    """
    Analyze resume text and provide improvement suggestions.
    
    Args:
        text: Resume text to analyze
        
    Returns:
        List of improvement suggestions
    """
    if not text:
        return ["Resume text is empty. Please provide your resume content."]
    
    suggestions = []
    text_lower = text.lower()
    word_count = len(text.split())

    # Check for experience section
    experience_keywords = ["experience", "work", "employment", "position", "role"]
    if not any(keyword in text_lower for keyword in experience_keywords):
        suggestions.append("Add an Experience section with bullet points.")

    # Check for projects section
    project_keywords = ["projects", "project", "portfolio", "work samples"]
    if not any(keyword in text_lower for keyword in project_keywords):
        suggestions.append("Add a Projects section showcasing your work.")

    # Check resume length
    if word_count < 120:
        suggestions.append(
            f"Resume is short ({word_count} words). "
            "Try adding more details and achievements."
        )

    # Check for action verbs
    action_verbs = [
        "built", "developed", "created", "designed", "achieved",
        "implemented", "managed", "led", "improved", "optimized"
    ]
    has_action_verbs = any(verb in text_lower for verb in action_verbs)
    if not has_action_verbs:
        suggestions.append(
            "Use action verbs like: Built, Developed, Created, "
            "Designed, Achieved, Implemented."
        )

    # Check for quantifiable achievements
    numbers = any(char.isdigit() for char in text)
    if not numbers:
        suggestions.append(
            "Add quantifiable achievements (e.g., 'Increased X by Y%', "
            "'Managed team of 5', 'Reduced costs by $Z')."
        )

    # Always include general tip
    if not suggestions:
        suggestions.append(
            "Resume looks good! Consider adding more specific achievements "
            "and metrics to stand out."
        )

    return suggestions
