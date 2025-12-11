"""Script to train and evaluate the Linear Regression model."""
import numpy as np
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from ml_model import CareerScoreModel

def train_and_evaluate():
    """Train the model and show detailed evaluation metrics."""
    print("=" * 60)
    print("LINEAR REGRESSION MODEL TRAINING")
    print("=" * 60)
    
    # Initialize and train model
    model = CareerScoreModel()
    model.train()
    
    print("\n" + "=" * 60)
    print("MODEL EVALUATION")
    print("=" * 60)
    
    # Test predictions on sample data
    test_cases = [
        (0, 5, "No skills match"),
        (1, 5, "1 out of 5 skills"),
        (2, 5, "2 out of 5 skills"),
        (3, 5, "3 out of 5 skills"),
        (4, 5, "4 out of 5 skills"),
        (5, 5, "Perfect match"),
        (3, 10, "3 out of 10 skills"),
        (7, 10, "7 out of 10 skills"),
        (10, 10, "Perfect match (10/10)"),
    ]
    
    print("\nSample Predictions:")
    print("-" * 60)
    print(f"{'Overlap':<8} {'Required':<10} {'Predicted':<12} {'Expected':<12} {'Description'}")
    print("-" * 60)
    
    for overlap, required, desc in test_cases:
        predicted = model.predict(overlap, required)
        expected = (overlap / required) * 100 if required > 0 else 0
        print(f"{overlap:<8} {required:<10} {predicted:<12.2f} {expected:<12.2f} {desc}")
    
    print("\n" + "=" * 60)
    print("Model Formula:")
    print("=" * 60)
    print(f"Score = {model.model.coef_[0]:.2f} * overlap + {model.model.coef_[1]:.2f} * required + {model.model.intercept_:.2f}")
    print(f"\nInterpretation:")
    print(f"  - Each matching skill adds ~{model.model.coef_[0]:.2f} points")
    print(f"  - Each required skill reduces score by ~{abs(model.model.coef_[1]):.2f} points")
    print(f"  - Base score (intercept): {model.model.intercept_:.2f}%")
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    train_and_evaluate()

