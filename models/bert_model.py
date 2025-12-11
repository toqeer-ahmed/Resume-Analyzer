"""BERT-based model for career score prediction using semantic similarity."""
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import os
from typing import List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')


class BERTCareerScoreModel:
    """BERT-based model to predict career match scores using semantic similarity."""
    
    def __init__(self, model_path: str = "bert_career_model.pkl", embedding_model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the BERT-based CareerScoreModel.
        
        Args:
            model_path: Path to save/load the trained model
            embedding_model_name: Name of the sentence transformer model to use
        """
        self.embedding_model_name = embedding_model_name
        self.model_path = model_path
        self.embedding_model = None
        self.regression_model = LinearRegression()
        self.is_trained = False
        self._load_embedding_model()
    
    def _load_embedding_model(self):
        """Load the sentence transformer model for embeddings."""
        try:
            print(f"Loading BERT embedding model: {self.embedding_model_name}...")
            self.embedding_model = SentenceTransformer(self.embedding_model_name)
            print("BERT model loaded successfully!")
        except Exception as e:
            print(f"Error loading BERT model: {e}")
            print("Falling back to a simpler model...")
            try:
                self.embedding_model = SentenceTransformer("paraphrase-MiniLM-L3-v2")
            except:
                raise Exception("Could not load any BERT model. Please install sentence-transformers.")
    
    def get_skill_embeddings(self, skills: List[str]) -> np.ndarray:
        """
        Get BERT embeddings for a list of skills.
        
        Args:
            skills: List of skill names
            
        Returns:
            Average embedding vector for all skills
        """
        if not skills:
            # Return zero vector if no skills
            return np.zeros(384)  # Default dimension for MiniLM models
        
        # Get embeddings for each skill
        embeddings = self.embedding_model.encode(skills, convert_to_numpy=True)
        
        # Return average embedding (mean pooling)
        return np.mean(embeddings, axis=0)
    
    def compute_semantic_similarity(self, skills1: List[str], skills2: List[str]) -> float:
        """
        Compute semantic similarity between two sets of skills using cosine similarity.
        
        Args:
            skills1: First set of skills
            skills2: Second set of skills
            
        Returns:
            Similarity score between 0 and 1
        """
        if not skills1 or not skills2:
            return 0.0
        
        # Get embeddings for both skill sets
        emb1 = self.get_skill_embeddings(skills1)
        emb2 = self.get_skill_embeddings(skills2)
        
        # Compute cosine similarity
        dot_product = np.dot(emb1, emb2)
        norm1 = np.linalg.norm(emb1)
        norm2 = np.linalg.norm(emb2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        similarity = dot_product / (norm1 * norm2)
        # Normalize to 0-1 range (cosine similarity is already in -1 to 1, but embeddings are usually positive)
        return max(0.0, min(1.0, (similarity + 1) / 2))
    
    def train(self, training_data: Optional[List[Tuple[List[str], List[str], float]]] = None) -> None:
        """
        Train the BERT-based model.
        
        Args:
            training_data: Optional list of (user_skills, required_skills, match_score) tuples.
                          If None, generates synthetic training data.
        """
        print("=" * 60)
        print("TRAINING BERT-BASED CAREER MATCHING MODEL")
        print("=" * 60)
        
        if training_data is None:
            # Generate synthetic training data
            training_data = self._generate_training_data()
        
        print(f"\nGenerating BERT embeddings for {len(training_data)} training examples...")
        
        X_features = []
        y_scores = []
        
        for user_skills, required_skills, true_score in training_data:
            # Feature 1: Semantic similarity between skill sets
            semantic_sim = self.compute_semantic_similarity(user_skills, required_skills)
            
            # Feature 2: Exact overlap count
            overlap_count = len(set(user_skills) & set(required_skills))
            
            # Feature 3: Total required skills
            total_required = len(required_skills)
            
            # Feature 4: User skill count
            user_skill_count = len(user_skills)
            
            # Feature 5: Overlap ratio
            overlap_ratio = overlap_count / total_required if total_required > 0 else 0
            
            # Combine features
            features = [
                semantic_sim,
                overlap_count,
                total_required,
                user_skill_count,
                overlap_ratio
            ]
            
            X_features.append(features)
            y_scores.append(true_score)
        
        X = np.array(X_features)
        y = np.array(y_scores)
        
        print(f"Training regression model on {len(X)} samples...")
        
        # Train the regression model
        self.regression_model.fit(X, y)
        self.is_trained = True
        
        # Evaluate model
        y_pred = self.regression_model.predict(X)
        mse = mean_squared_error(y, y_pred)
        r2 = r2_score(y, y_pred)
        
        print("\n" + "=" * 60)
        print("BERT MODEL TRAINING SUMMARY")
        print("=" * 60)
        print(f"Training samples: {len(X)}")
        print(f"Mean Squared Error: {mse:.2f}")
        print(f"R² Score: {r2:.4f}")
        print(f"\nModel Features:")
        print(f"  1. Semantic Similarity (BERT embeddings)")
        print(f"  2. Exact Overlap Count")
        print(f"  3. Total Required Skills")
        print(f"  4. User Skill Count")
        print(f"  5. Overlap Ratio")
        print(f"\nModel Coefficients: {self.regression_model.coef_}")
        print(f"Model Intercept: {self.regression_model.intercept_:.2f}")
        
        # Save model
        try:
            model_data = {
                'regression_model': self.regression_model,
                'embedding_model_name': self.embedding_model_name,
                'is_trained': True
            }
            with open(self.model_path, "wb") as f:
                pickle.dump(model_data, f)
            print(f"\n[SUCCESS] BERT model trained and saved to {self.model_path}")
        except Exception as e:
            print(f"\n[ERROR] Error saving model: {e}")
    
    def _generate_training_data(self) -> List[Tuple[List[str], List[str], float]]:
        """Generate synthetic training data for model training with semantic considerations."""
        # Common skills database organized by category
        web_skills = ["html", "css", "javascript", "react", "frontend", "node", "api"]
        backend_skills = ["python", "java", "django", "sql", "databases", "backend", "api"]
        data_skills = ["python", "machine learning", "data analysis", "excel", "statistics", "sql", "ml", "sklearn"]
        ml_skills = ["python", "machine learning", "deep learning", "ml", "sklearn", "statistics", "mathematics"]
        devops_skills = ["linux", "docker", "ci/cd", "cloud", "aws", "azure", "devops", "monitoring"]
        security_skills = ["networking", "security", "linux", "monitoring"]
        mobile_skills = ["java", "kotlin", "android"]
        
        all_skills = list(set(web_skills + backend_skills + data_skills + ml_skills + devops_skills + security_skills + mobile_skills))
        
        training_data = []
        
        # Generate various scenarios with more realistic distributions
        print("Generating training examples...")
        for i in range(200):  # Increased to 200 for better training
            # Random required skills (3-10 skills)
            num_required = np.random.randint(3, 11)
            required_skills = np.random.choice(all_skills, num_required, replace=False).tolist()
            
            # User skills - various overlap scenarios
            # Use different distributions for more variety
            if i < 50:
                # Perfect matches (100%)
                overlap_ratio = 1.0
            elif i < 100:
                # High matches (70-100%)
                overlap_ratio = 0.7 + np.random.random() * 0.3
            elif i < 150:
                # Medium matches (30-70%)
                overlap_ratio = 0.3 + np.random.random() * 0.4
            else:
                # Low matches (0-30%)
                overlap_ratio = np.random.random() * 0.3
            
            num_user = max(1, int(num_required * (0.3 + overlap_ratio * 1.2)))
            
            # Create user skills with controlled overlap
            num_overlap = max(0, min(int(num_required * overlap_ratio), num_required))
            user_skills = required_skills[:num_overlap].copy() if num_overlap > 0 else []
            
            # Add some random skills (not in required)
            remaining_skills = [s for s in all_skills if s not in required_skills]
            if remaining_skills:
                num_additional = min(num_user - num_overlap, len(remaining_skills))
                if num_additional > 0:
                    additional = np.random.choice(remaining_skills, num_additional, replace=False).tolist()
                    user_skills.extend(additional)
            
            # Calculate true score with some semantic similarity boost
            base_score = (num_overlap / num_required) * 100 if num_required > 0 else 0
            
            # Add semantic similarity component (if embedding model is loaded)
            if self.embedding_model is not None:
                try:
                    semantic_sim = self.compute_semantic_similarity(user_skills, required_skills)
                    # Boost score by up to 10% based on semantic similarity
                    semantic_boost = semantic_sim * 10
                    true_score = min(100, base_score + semantic_boost)
                except:
                    true_score = base_score
            else:
                true_score = base_score
            
            true_score = min(100, max(0, true_score))
            
            training_data.append((user_skills, required_skills, true_score))
        
        return training_data
    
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
                model_data = pickle.load(f)
            
            self.regression_model = model_data['regression_model']
            self.is_trained = model_data.get('is_trained', False)
            
            # Reload embedding model if needed
            if self.embedding_model is None:
                self._load_embedding_model()
            
            return True
        except Exception as e:
            print(f"Error loading BERT model: {e}")
            return False
    
    def predict(self, user_skills: List[str], required_skills: List[str]) -> float:
        """
        Predict career match score using BERT embeddings.
        
        Args:
            user_skills: List of skills the user has
            required_skills: List of skills required for the role
            
        Returns:
            Predicted match score (percentage 0-100)
        """
        if not self.is_trained:
            if not self.load():
                print("Model not trained. Training now...")
                self.train()
        
        # Normalize skills to lowercase
        user_skills = [s.lower().strip() for s in user_skills]
        required_skills = [s.lower().strip() for s in required_skills]
        
        # Compute features
        semantic_sim = self.compute_semantic_similarity(user_skills, required_skills)
        overlap_count = len(set(user_skills) & set(required_skills))
        total_required = len(required_skills)
        user_skill_count = len(user_skills)
        overlap_ratio = overlap_count / total_required if total_required > 0 else 0
        
        # Create feature vector
        features = np.array([[
            semantic_sim,
            overlap_count,
            total_required,
            user_skill_count,
            overlap_ratio
        ]])
        
        # Predict
        prediction = self.regression_model.predict(features)[0]
        
        # Clamp between 0 and 100
        return max(0.0, min(100.0, prediction))


if __name__ == "__main__":
    # Train the BERT model
    print("Initializing BERT-based Career Score Model...")
    model = BERTCareerScoreModel()
    print("\nStarting training...")
    model.train()
    print("\nBERT model training completed!")

