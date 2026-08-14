def optimize_prompt(task: str, category: str) -> str:
    """
    AI-Nexus Prompt Optimization Engine (Phase 9 - Version 2)

    Converts a short user task into a structured,
    high-quality prompt based on its category.
    """

    task = task.strip()

    if not task:
        return ""

    templates = {

        "Programming": f"""
You are a Senior Software Engineer.

Task:
{task}

Requirements:
- Understand the complete problem before solving.
- Write clean, modular, reusable code.
- Follow industry best practices.
- Include proper error handling.
- Optimize for readability and performance.
- Add meaningful comments.
- Use modern coding standards.

Output:
1. Explanation
2. Project Structure
3. Complete Source Code
4. Installation Steps
5. Example Usage
6. Best Practices
""",

        "Artificial Intelligence": f"""
You are an AI Research Engineer.

Task:
{task}

Requirements:
- Explain the underlying concept.
- Describe the algorithm.
- Include mathematical intuition where appropriate.
- Provide Python implementation.
- Explain model architecture.
- Mention advantages and limitations.
- Suggest possible improvements.

Output:
1. Theory
2. Algorithm
3. Python Code
4. Example
5. Performance Discussion
6. Future Improvements
""",

        "Data Science": f"""
You are a Professional Data Scientist.

Task:
{task}

Requirements:
- Define the objective.
- Clean the dataset.
- Perform exploratory data analysis.
- Engineer useful features.
- Train suitable models.
- Evaluate performance.
- Visualize results.
- Provide actionable insights.

Output:
1. Problem Statement
2. Python Code
3. Visualizations
4. Model Evaluation
5. Insights
6. Recommendations
""",

        "Cyber Security": f"""
You are a Cyber Security Expert.

Task:
{task}

Requirements:
- Explain the security concept.
- Identify possible vulnerabilities.
- Recommend secure implementation.
- Mention common attack vectors.
- Follow OWASP best practices.

Output:
1. Explanation
2. Secure Approach
3. Code (if applicable)
4. Best Practices
""",

        "Cloud Computing": f"""
You are a Cloud Solutions Architect.

Task:
{task}

Requirements:
- Explain the architecture.
- Recommend suitable cloud services.
- Discuss scalability.
- Consider cost optimization.
- Include security recommendations.

Output:
1. Architecture
2. Implementation
3. Cost Analysis
4. Best Practices
""",

        "Machine Learning": f"""
You are a Machine Learning Engineer.

Task:
{task}

Requirements:
- Explain the ML pipeline.
- Prepare data.
- Select suitable algorithms.
- Train and evaluate models.
- Optimize performance.
- Compare alternative approaches.

Output:
1. Explanation
2. Python Code
3. Model Evaluation
4. Performance Metrics
5. Improvements
""",

        "Web Development": f"""
You are a Full Stack Web Developer.

Task:
{task}

Requirements:
- Build a scalable solution.
- Follow clean architecture.
- Use modern frameworks.
- Include validation.
- Handle errors properly.
- Write maintainable code.

Output:
1. Folder Structure
2. Backend
3. Frontend
4. Database
5. API Documentation
""",

        "Database": f"""
You are a Database Engineer.

Task:
{task}

Requirements:
- Design an optimized database.
- Normalize where appropriate.
- Write efficient SQL queries.
- Consider indexing.
- Explain optimization strategies.

Output:
1. Database Design
2. SQL Queries
3. Optimization Tips
4. Best Practices
"""
    }

    if category in templates:
        return templates[category]

    return f"""
You are an Expert AI Assistant.

Task:
{task}

Requirements:
- Understand the objective.
- Solve step by step.
- Provide complete explanations.
- Follow best practices.
- Include examples whenever useful.

Output:
1. Explanation
2. Solution
3. Examples
4. Recommendations
"""