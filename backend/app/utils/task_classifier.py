import re


def contains_keyword(text: str, keyword: str) -> bool:
    """
    Check whether a keyword exists as a complete word or phrase.
    Prevents substring collisions such as:
    'program' matching 'programs'.
    """
    pattern = r"\b" + re.escape(keyword) + r"\b"
    return re.search(pattern, text, re.IGNORECASE) is not None


def classify_task(task: str):

    text = task.lower().strip()

    # ==========================
    # Large Language Model / LLM
    # ==========================

    if any(contains_keyword(text, keyword) for keyword in [
        "llm",
        "large language model",
        "language model",
        "transformer",
        "gpt",
        "chatbot",
        "chatbot model",
        "foundation model",
        "prompt engineering",
        "generative ai",
        "generative artificial intelligence",
    ]):

        return {
            "category": "Artificial Intelligence",
            "domain": "LLM Development",
            "technique": "AI Research Planning",
            "reason":
                "LLM tasks require model architecture, prompt design, "
                "training strategy, evaluation and reasoning."
        }

    # ==========================
    # Artificial Intelligence
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "artificial intelligence",
        "artificial intelligence is",
        "ai system",
        "ai application",
        "ai agent",
        "ai agents",
        "intelligent system",
        "computer vision",
        "natural language processing",
        "nlp",
        "deep learning",
        "neural network",
        "neural networks",
        "reinforcement learning",
    ]):

        return {
            "category": "Artificial Intelligence",
            "domain": "Artificial Intelligence",
            "technique": "AI Problem Analysis",
            "reason":
                "Artificial intelligence tasks require reasoning about "
                "intelligent systems, algorithms and AI concepts."
        }

    # ==========================
    # Machine Learning
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "machine learning",
        "ml model",
        "prediction",
        "predict",
        "regression",
        "classification model",
        "clustering",
        "dataset",
        "training model",
        "model training",
        "train a model",
        "train model",
        "feature engineering",
        "scikit-learn",
        "sklearn",
        "cross validation",
        "cross-validation",
        "random forest",
        "decision tree",
        "support vector machine",
        "svm",
        "knn",
    ]):

        return {
            "category": "Machine Learning",
            "domain": "Data Science",
            "technique": "Machine Learning Pipeline",
            "reason":
                "Machine learning tasks require data processing, "
                "model training, evaluation and prediction."
        }

    # ==========================
    # Data Science
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "pandas",
        "numpy",
        "data analysis",
        "data analytics",
        "data science",
        "data visualization",
        "visualization",
        "analytics",
        "data cleaning",
        "data preprocessing",
        "matplotlib",
        "seaborn",
        "scipy",
        "statistics",
        "statistical analysis",
    ]):

        return {
            "category": "Data Science",
            "domain": "Data Analytics",
            "technique": "Data Analysis Workflow",
            "reason":
                "Data science tasks require data processing, analysis, "
                "visualization and statistical methods."
        }

    # ==========================
    # Mathematics
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "calculate",
        "calculation",
        "factorial",
        "permutation",
        "combination",
        "probability",
        "statistics",
        "equation",
        "solve equation",
        "algebra",
        "calculus",
        "derivative",
        "integral",
        "matrix",
        "matrices",
        "geometry",
        "trigonometry",
        "percentage",
        "mean",
        "median",
        "standard deviation",
    ]):

        return {
            "category": "Mathematics",
            "domain": "Mathematics",
            "technique": "Mathematical Problem Solving",
            "reason":
                "Mathematical tasks require calculation, logical reasoning "
                "and problem-solving methods."
        }

    # ==========================
    # Full Stack Development
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "react",
        "fastapi",
        "frontend",
        "backend",
        "website",
        "web application",
        "web app",
        "rest api",
        "api development",
        "html",
        "css",
        "javascript",
        "typescript",
        "node.js",
        "nodejs",
        "express",
        "django",
        "flask",
    ]):

        return {
            "category": "Full Stack Development",
            "domain": "Web Application",
            "technique": "Software Architecture Planning",
            "reason":
                "Web development tasks require application architecture, "
                "frontend, backend and API design."
        }

    # ==========================
    # Programming
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "python",
        "java",
        "c++",
        "c programming",
        "javascript",
        "typescript",
        "program",
        "programming",
        "write code",
        "write a program",
        "code",
        "coding",
        "debug",
        "debugging",
        "error in my code",
        "fix my code",
        "function",
        "class",
        "algorithm",
        "data structure",
    ]):

        return {
            "category": "Programming",
            "domain": "Software Development",
            "technique": "Prompt Chaining",
            "reason":
                "Programming tasks require planning, implementation, "
                "testing and debugging."
        }

    # ==========================
    # Writing
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "write an essay",
        "write a paragraph",
        "write an email",
        "write a message",
        "write a story",
        "write a caption",
        "rewrite",
        "rephrase",
        "proofread",
        "grammar",
        "summarize",
        "summary",
        "blog post",
        "article",
        "content writing",
        "creative writing",
    ]):

        return {
            "category": "Writing",
            "domain": "Content Creation",
            "technique": "Structured Writing",
            "reason":
                "Writing tasks require understanding the intended audience, "
                "purpose, structure and communication style."
        }

    # ==========================
    # Research
    # ==========================

    elif any(contains_keyword(text, keyword) for keyword in [
        "research",
        "compare",
        "comparison",
        "advantages and disadvantages",
        "pros and cons",
        "explain in detail",
        "research paper",
        "literature review",
        "find information",
    ]):

        return {
            "category": "Research",
            "domain": "Information Research",
            "technique": "Research and Analysis",
            "reason":
                "Research tasks require information gathering, comparison "
                "and structured analysis."
        }

    # ==========================
    # General / Default
    # ==========================

    else:

        return {
            "category": "General",
            "domain": "General Knowledge",
            "technique": "Direct Answer",
            "reason":
                "The task does not match a specialized category and "
                "can be handled as a general question."
        }