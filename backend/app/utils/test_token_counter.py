from app.utils.token_counter import count_tokens


original = (
    "Can you please help me to write a Python program "
    "that is able to calculate the factorial of a given number?."
)

optimized = (
    "write a Python program that can calculate "
    "the factorial of a number."
)

original_tokens = count_tokens(original)
optimized_tokens = count_tokens(optimized)

saved_tokens = max(original_tokens - optimized_tokens, 0)

saving_percent = (
    (saved_tokens / original_tokens) * 100
    if original_tokens > 0
    else 0
)

print("Original prompt:")
print(original)

print("\nOptimized prompt:")
print(optimized)

print("\nToken Analysis")
print("-----------------------")
print(f"Original tokens   : {original_tokens}")
print(f"Optimized tokens  : {optimized_tokens}")
print(f"Saved tokens      : {saved_tokens}")
print(f"Saving percentage : {saving_percent:.2f}%")