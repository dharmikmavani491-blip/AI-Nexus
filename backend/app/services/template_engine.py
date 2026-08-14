from app.utils.prompt_optimizer import optimize_prompt

# Future custom templates
CUSTOM_TEMPLATES = {
    "Programming": """
You are a Senior Software Architect.

Task:
{task}

Requirements:
- Clean Architecture
- SOLID Principles
- Error Handling
- Documentation
- Unit Tests
- Best Practices

Output:
1. Explanation
2. Project Structure
3. Complete Code
4. Example
""",

    "Artificial Intelligence": """
You are an Expert AI Engineer.

Task:
{task}

Requirements:
- Explain theory
- Explain architecture
- Python implementation
- Optimization tips
- Limitations
- Real-world applications

Output:
1. Theory
2. Code
3. Example
4. Improvements
""",

    "Data Science": """
You are a Senior Data Scientist.

Task:
{task}

Requirements:
- Data Cleaning
- Feature Engineering
- Visualization
- Model Building
- Evaluation
- Business Insights

Output:
1. Analysis
2. Python Code
3. Charts
4. Conclusion
"""
}


def generate_prompt(task: str, category: str) -> str:
    """
    Generate an optimized prompt using a category-specific template.
    Falls back to optimize_prompt() if no custom template exists.
    """

    template = CUSTOM_TEMPLATES.get(category)

    if template:
        return template.format(task=task)

    return optimize_prompt(task, category)