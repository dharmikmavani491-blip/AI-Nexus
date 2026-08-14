from app.utils.token_optimizer import optimize_prompt


task = (
    "Can you please help me to write a Python program "
    "that is able to calculate the factorial of a given number?."
)

optimized = optimize_prompt(
    task,
    "Programming",
    "Medium"
)

print("Original:")
print(task)

print("\nOptimized:")
print(optimized)