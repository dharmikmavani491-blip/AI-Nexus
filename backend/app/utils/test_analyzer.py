from app.services.analyzer_service import analyze_task


TEST_PROMPTS = [
    "Can you please help me to write a Python program that can sort a list in order to organize the data?",

    "Could you please provide a detailed explanation of quantum entanglement to a beginner in order to help me understand the topic?",

    "Can you please help me to analyze customer churn using a CSV dataset in order to understand the customer behavior?",

    "Could you please design a PostgreSQL database for an e-commerce website for the purpose of managing customers products and orders?",

    "Can you please write an essay about climate change with the aim of explaining its major environmental effects?",

    "Could you please compare India and Japan's economies in order to understand their major economic differences?",

    "Can you please provide a detailed explanation of how DNS works in order to help me understand the topic?",

    "Could you please create a marketing strategy for a new clothing brand with the goal of increasing brand awareness?",

    "Can you please calculate the probability of getting two heads in three coin tosses in order to solve this mathematics problem?",

    "Could you please provide a detailed explanation of how the human immune system fights viruses in order to help me understand immunity?",
]


for index, prompt in enumerate(TEST_PROMPTS, start=1):

    print("=" * 70)
    print(f"TEST {index}")
    print("=" * 70)

    print("PROMPT:")
    print(prompt)

    try:
        result = analyze_task(prompt)

        print()
        print("CATEGORY:")
        print(result.analysis.category)

        print("DOMAIN:")
        print(result.analysis.domain)

        print("DIFFICULTY:")
        print(result.analysis.difficulty)

        print("BEST AI:")
        print(result.recommendation.best_ai)

        print("MODEL ROUTER:")
        print(result.model_router.best_model.name)

        print("RECOMMENDATION ENGINE:")
        print(result.recommendation_engine.best_model)

        print("FINAL DECISION:")
        print(result.decision.recommended_model)

        print("ORIGINAL TOKENS:")
        print(result.tokens.input)

        print("OPTIMIZED TOKENS:")
        print(
            result.tokens.input
            - result.token_saving.saved_tokens
        )

        print("TOKEN SAVING:")
        print(
            f"saved_tokens={result.token_saving.saved_tokens} "
            f"saving_percent={result.token_saving.saving_percent}"
        )

        print("OPTIMIZED PROMPT:")
        print(result.optimized_prompt)

    except Exception as e:
        print()
        print("ERROR:")
        print(type(e).__name__, str(e))

    print()