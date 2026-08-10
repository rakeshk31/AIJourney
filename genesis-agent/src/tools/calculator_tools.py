def calculate_expression(expression):

    if expression is None:
        return "Calculation failed: no expression was provided."

    expression = str(expression).strip()

    if not expression:
        return "Calculation failed: empty expression."

    try:

        result = eval(
            expression,
            {"__builtins__": {}},
            {}
        )

        return result

    except Exception as error:

        return (
            f"Calculation failed: invalid expression "
            f"'{expression}'."
        )