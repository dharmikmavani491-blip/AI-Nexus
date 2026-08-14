from app.models.cost import ModelCost


def estimate_cost(input_tokens, output_tokens):

    pricing = {
        "GPT-5.5": (0.000005, 0.000015),
        "Claude": (0.0000045, 0.000014),
        "Gemini": (0.0000035, 0.000012)
    }

    results = []

    for model, (input_price, output_price) in pricing.items():

        input_cost = round(input_tokens * input_price, 6)
        output_cost = round(output_tokens * output_price, 6)
        total_cost = round(input_cost + output_cost, 6)

        results.append(
            ModelCost(
                model=model,
                estimated_input_cost=input_cost,
                estimated_output_cost=output_cost,
                estimated_total_cost=total_cost
            )
        )

    return results