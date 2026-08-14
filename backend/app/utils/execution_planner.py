from typing import List


def generate_execution_plan(
    task: str,
    category: str
) -> List[dict]:
    """
    Generate an execution plan based on the task category
    and the type of work requested.
    """

    task_lower = task.lower()

    # ---------------------------------------------------------
    # PROGRAMMING
    # ---------------------------------------------------------
    if category == "Programming":

        return [
            {
                "step": 1,
                "title": "Understand",
                "description": f"Analyze the programming task: {task}"
            },
            {
                "step": 2,
                "title": "Design",
                "description": "Plan the solution, logic, and required components."
            },
            {
                "step": 3,
                "title": "Implement",
                "description": "Write the required code using appropriate programming practices."
            },
            {
                "step": 4,
                "title": "Test",
                "description": "Test the solution and identify possible errors or edge cases."
            },
            {
                "step": 5,
                "title": "Review",
                "description": "Review the final solution and improve code quality if necessary."
            }
        ]

    # ---------------------------------------------------------
    # ARTIFICIAL INTELLIGENCE
    # ---------------------------------------------------------
    elif category == "Artificial Intelligence":

        # Explanation / learning task
        if any(word in task_lower for word in [
            "explain",
            "what is",
            "difference",
            "types",
            "concept",
            "learn",
            "describe"
        ]):

            return [
                {
                    "step": 1,
                    "title": "Understand",
                    "description": f"Identify the main AI concept in: {task}"
                },
                {
                    "step": 2,
                    "title": "Explain Concepts",
                    "description": "Explain the fundamental concepts in a clear and structured way."
                },
                {
                    "step": 3,
                    "title": "Compare & Analyze",
                    "description": "Compare related concepts and explain their key differences."
                },
                {
                    "step": 4,
                    "title": "Give Examples",
                    "description": "Provide simple real-world or practical examples."
                },
                {
                    "step": 5,
                    "title": "Summarize",
                    "description": "Summarize the important points and practical takeaways."
                }
            ]

        # ML development task
        elif any(word in task_lower for word in [
            "train",
            "model",
            "dataset",
            "prediction",
            "classification",
            "regression",
            "machine learning project"
        ]):

            return [
                {
                    "step": 1,
                    "title": "Problem Definition",
                    "description": f"Define the AI/ML problem: {task}"
                },
                {
                    "step": 2,
                    "title": "Data Collection",
                    "description": "Collect and inspect the required dataset."
                },
                {
                    "step": 3,
                    "title": "Preprocessing",
                    "description": "Clean, transform, and prepare the data."
                },
                {
                    "step": 4,
                    "title": "Model Training",
                    "description": "Select, train, and tune an appropriate machine learning model."
                },
                {
                    "step": 5,
                    "title": "Evaluation",
                    "description": "Evaluate the model and analyze its performance."
                }
            ]

        # General AI task
        else:

            return [
                {
                    "step": 1,
                    "title": "Analyze",
                    "description": f"Understand the AI task: {task}"
                },
                {
                    "step": 2,
                    "title": "Plan",
                    "description": "Determine the appropriate AI approach."
                },
                {
                    "step": 3,
                    "title": "Develop",
                    "description": "Apply the required AI concepts or techniques."
                },
                {
                    "step": 4,
                    "title": "Evaluate",
                    "description": "Check the quality and correctness of the result."
                },
                {
                    "step": 5,
                    "title": "Review",
                    "description": "Improve the final solution and summarize the result."
                }
            ]

    # ---------------------------------------------------------
    # MATHEMATICS
    # ---------------------------------------------------------
    elif category == "Mathematics":

        return [
            {
                "step": 1,
                "title": "Understand",
                "description": f"Identify what needs to be calculated or solved: {task}"
            },
            {
                "step": 2,
                "title": "Identify Method",
                "description": "Determine the appropriate mathematical formula or method."
            },
            {
                "step": 3,
                "title": "Calculate",
                "description": "Perform the required mathematical calculations."
            },
            {
                "step": 4,
                "title": "Verify",
                "description": "Check the calculation for accuracy."
            },
            {
                "step": 5,
                "title": "Present Answer",
                "description": "Provide the final answer with a clear explanation."
            }
        ]

    # ---------------------------------------------------------
    # DEFAULT / GENERAL TASK
    # ---------------------------------------------------------
    else:

        return [
            {
                "step": 1,
                "title": "Analyze",
                "description": f"Understand the task: {task}"
            },
            {
                "step": 2,
                "title": "Research",
                "description": "Collect the required information."
            },
            {
                "step": 3,
                "title": "Plan",
                "description": "Create a strategy for solving the task."
            },
            {
                "step": 4,
                "title": "Execute",
                "description": "Complete the task using the appropriate approach."
            },
            {
                "step": 5,
                "title": "Review",
                "description": "Verify and improve the final result."
            }
        ]