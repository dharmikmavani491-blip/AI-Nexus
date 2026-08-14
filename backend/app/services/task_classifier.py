from typing import Dict


class TaskClassifier:
    """
    Classifies user tasks into AI domains.
    """

    def analyze(self, task: str) -> Dict:
        text = task.lower()

        # Machine Learning
        if any(word in text for word in [
            "machine learning",
            "ml model",
            "prediction",
            "regression",
            "classification",
            "dataset",
            "training model"
        ]):
            return {
                "category": "Machine Learning",
                "domain": "Data Science",
                "difficulty": "Medium"
            }

        # Large Language Model
        elif any(word in text for word in [
            "llm",
            "large language model",
            "transformer",
            "gpt model",
            "language model"
        ]):
            return {
                "category": "Artificial Intelligence",
                "domain": "LLM Development",
                "difficulty": "Expert"
            }

        # Full Stack Development
        elif any(word in text for word in [
            "react",
            "fastapi",
            "frontend",
            "backend",
            "website",
            "web application"
        ]):
            return {
                "category": "Full Stack Development",
                "domain": "Web Application",
                "difficulty": "Hard"
            }

        # Mobile Development
        elif any(word in text for word in [
            "android",
            "ios",
            "flutter",
            "mobile app"
        ]):
            return {
                "category": "Mobile Development",
                "domain": "Application Development",
                "difficulty": "Medium"
            }

        # Data Science
        elif any(word in text for word in [
            "data analysis",
            "pandas",
            "numpy",
            "visualization"
        ]):
            return {
                "category": "Data Science",
                "domain": "Data Analytics",
                "difficulty": "Medium"
            }

        # Programming Default
        else:
            return {
                "category": "Programming",
                "domain": "Software Development",
                "difficulty": "Medium"
            }


task_classifier = TaskClassifier()