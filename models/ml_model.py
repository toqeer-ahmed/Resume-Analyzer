"""Machine Learning model for career score prediction."""
import numpy as np
from sklearn.linear_model import LinearRegression
import pickle
import os
from typing import Optional


class CareerScoreModel:
    """Model to predict career match scores based on skills."""
    
    def __init__(self, model_path: str = "career_score_model.pkl"):
        """
        Initialize the CareerScoreModel.
        
        Args:
            model_path: Path to save/load the trained model
        """
        self.model = LinearRegression()
        self.model_path = model_path
        self.is_trained = False

    def train(self) -> None:
        """
        Train the model with comprehensive training data.
        
        Training data format: X = [overlap_skills, total_required_skills]
        Target: percentage match score (0-100)
        
        The model learns to predict match score based on:
        - overlap_skills: Number of matching skills between user and role
        - total_required_skills: Total number of skills required for the role
        """
        from sklearn.metrics import mean_squared_error, r2_score
        
        # Comprehensive training data
        # X = [overlap_skills, total_required_skills]
        # y = percentage match score
        
        # Generate realistic training examples
        training_examples = []
        
        # Perfect matches (100% score)
        for req in range(3, 12):
            training_examples.append([req, req, 100.0])  # [overlap, required, score]
        
        # Partial matches - linear relationship
        for req in range(3, 12):
            for overlap in range(req + 1):
                if overlap == 0:
                    score = 0.0
                elif overlap == req:
                    score = 100.0
                else:
                    # Base score from percentage
                    base_score = (overlap / req) * 100
                    # Add some variation for realism
                    score = base_score
                training_examples.append([overlap, req, score])
        
        # Edge cases
        training_examples.extend([
            [0, 3, 0.0],      # No skills match
            [0, 5, 0.0],      # No skills match
            [1, 10, 10.0],    # Very low match
            [2, 10, 20.0],    # Low match
            [5, 10, 50.0],    # Half match
            [8, 10, 80.0],    # High match
            [10, 10, 100.0],  # Perfect match
            [1, 3, 33.3],     # One third
            [2, 3, 66.7],     # Two thirds
            [1, 4, 25.0],     # Quarter
            [3, 4, 75.0],     # Three quarters
        ])
        
        # Convert to numpy arrays
        X = np.array([[ex[0], ex[1]] for ex in training_examples])
        y = np.array([ex[2] for ex in training_examples])
        
        # Train the model
        self.model.fit(X, y)
        self.is_trained = True
        
        # Evaluate model performance
        y_pred = self.model.predict(X)
        mse = mean_squared_error(y, y_pred)
        r2 = r2_score(y, y_pred)
        
        print(f"Model Training Summary:")
        print(f"  Training samples: {len(X)}")
        print(f"  Mean Squared Error: {mse:.2f}")
        print(f"  R² Score: {r2:.4f}")
        print(f"  Model coefficients: {self.model.coef_}")
        print(f"  Model intercept: {self.model.intercept_:.2f}")

        # Save model
        try:
            with open(self.model_path, "wb") as f:
                pickle.dump(self.model, f)
            print(f"[SUCCESS] Model trained and saved to {self.model_path}")
        except Exception as e:
            print(f"[ERROR] Error saving model: {e}")

    def load(self) -> bool:
        """
        Load a pre-trained model from file.
        
        Returns:
            True if model loaded successfully, False otherwise
        """
        if not os.path.exists(self.model_path):
            return False
        
        try:
            with open(self.model_path, "rb") as f:
                self.model = pickle.load(f)
            self.is_trained = True
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False

    def predict(self, skills_user: int, skills_required: int) -> float:
        """
        Predict career match score.
        
        Args:
            skills_user: Number of skills the user has
            skills_required: Number of skills required for the role
            
        Returns:
            Predicted match score (percentage)
        """
        if not self.is_trained:
            # Try to load existing model, otherwise train
            if not self.load():
                print("Model not trained. Training now...")
                self.train()
        
        if skills_user < 0 or skills_required < 0:
            raise ValueError("Skills counts must be non-negative")
        
        x = np.array([[skills_user, skills_required]])
        prediction = self.model.predict(x)[0]
        # Clamp prediction between 0 and 100
        return max(0, min(100, prediction))


if __name__ == "__main__":
    # Train the model when run directly
    model = CareerScoreModel()
    model.train()
    print("Model training completed!")
