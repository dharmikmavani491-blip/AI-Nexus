def analyze_complexity(task: str):

    task_lower = task.lower()

    score = 0
    reasons = []

    # ==========================================
    # Prompt Length
    # ==========================================

    word_count = len(task.split())

    if word_count >= 40:
        score += 30
        reasons.append("Very detailed prompt")

    elif word_count >= 20:
        score += 20
        reasons.append("Long prompt detected")

    elif word_count >= 10:
        score += 10
        reasons.append("Moderate prompt length")

    # ==========================================
    # Programming Technologies
    # ==========================================

    programming_keywords = [
        "python",
        "java",
        "javascript",
        "typescript",
        "react",
        "next",
        "vue",
        "angular",
        "html",
        "css",
        "tailwind",
        "bootstrap",
        "fastapi",
        "django",
        "flask",
        "node",
        "express",
        "mongodb",
        "mysql",
        "postgresql",
        "sqlite",
        "firebase",
        "docker",
        "kubernetes",
        "api",
        "graphql",
        "redis"
    ]

    programming_count = sum(
        keyword in task_lower
        for keyword in programming_keywords
    )

    if programming_count >= 5:
        score += 35
        reasons.append("Multiple software technologies")

    elif programming_count >= 3:
        score += 25
        reasons.append("Several programming technologies")

    elif programming_count >= 1:
        score += 10
        reasons.append("Programming task")

    # ==========================================
    # Artificial Intelligence
    # ==========================================

    ai_keywords = [
        "ai",
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "llm",
        "chatgpt",
        "gpt",
        "claude",
        "gemini",
        "transformer",
        "neural network",
        "computer vision",
        "nlp",
        "rag",
        "langchain",
        "huggingface",
        "tensorflow",
        "keras",
        "pytorch",
        "scikit",
        "scikit-learn",
        "xgboost",
        "lightgbm"
    ]

    ai_count = sum(
        keyword in task_lower
        for keyword in ai_keywords
    )

    if ai_count >= 3:
        score += 35
        reasons.append("Advanced AI pipeline")

    elif ai_count >= 1:
        score += 25
        reasons.append("AI reasoning required")

    # ==========================================
    # Database
    # ==========================================

    database_keywords = [
        "database",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "sqlite",
        "firebase"
    ]

    if any(db in task_lower for db in database_keywords):
        score += 15
        reasons.append("Database integration")

    # ==========================================
    # Authentication
    # ==========================================

    auth_keywords = [
        "authentication",
        "login",
        "jwt",
        "oauth",
        "firebase auth"
    ]

    if any(auth in task_lower for auth in auth_keywords):
        score += 10
        reasons.append("Authentication system")

    # ==========================================
    # Deployment
    # ==========================================

    deploy_keywords = [
        "deploy",
        "deployment",
        "aws",
        "azure",
        "gcp",
        "vercel",
        "netlify",
        "docker",
        "kubernetes"
    ]

    if any(item in task_lower for item in deploy_keywords):
        score += 15
        reasons.append("Deployment required")

    # ==========================================
    # API
    # ==========================================

    if "api" in task_lower:
        score += 10
        reasons.append("API development")

    # ==========================================
    # UI
    # ==========================================

    if any(word in task_lower for word in [
        "ui",
        "ux",
        "frontend",
        "dashboard",
        "responsive"
    ]):
        score += 10
        reasons.append("Frontend interface")

    # ==========================================
    # Clamp Score
    # ==========================================

    score = min(score, 100)

    # ==========================================
    # Complexity Level
    # ==========================================

    if score <= 30:
        level = "Easy"

    elif score <= 70:
        level = "Medium"

    else:
        level = "Hard"

    # ==========================================
    # Default Reason
    # ==========================================

    if not reasons:
        reasons.append("Simple general task")

    return {
        "level": level,
        "score": score,
        "reasons": reasons
    }