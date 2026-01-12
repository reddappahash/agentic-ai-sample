import datetime

def get_current_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def calculator(expression: str):
    try:
        return eval(expression)
    except Exception as e:
        return f"Error: {e}"
