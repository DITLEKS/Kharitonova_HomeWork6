
from fastapi import FastAPI
from pydantic import BaseModel
import re

app = FastAPI()

# Модель для хранения выражения
class Calculator:
    def __init__(self):
        self.expression = ""
        self.result = None
    
    def add(self, a: float, b: float) -> float:
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Деление на ноль")
        return a / b
    
    def evaluate_expression(self, expr: str) -> float:
        # Удаляем пробелы
        expr = expr.replace(" ", "")
        
        # Проверяем безопасность (только числа, операторы, скобки)
        if not re.match(r'^[0-9+\-*/().]+$', expr):
            raise ValueError("Недопустимые символы в выражении")
        
        try:
            # Используем eval с ограничениями
            result = eval(expr)
            return float(result)
        except ZeroDivisionError:
            raise ValueError("Деление на ноль")
        except Exception as e:
            raise ValueError(f"Ошибка при вычислении: {str(e)}")
    
    def set_expression(self, expr: str):
        self.expression = expr
    
    def get_expression(self) -> str:
        return self.expression
    
    def execute(self) -> float:
        if not self.expression:
            raise ValueError("Выражение пусто")
        self.result = self.evaluate_expression(self.expression)
        return self.result

# Создаём экземпляр калькулятора
calc = Calculator()

# Простые операции
@app.get("/add/")
def add(a: float, b: float):
    result = calc.add(a, b)
    return {"result": result}

@app.get("/subtract/")
def subtract(a: float, b: float):
    result = calc.subtract(a, b)
    return {"result": result}

@app.get("/multiply/")
def multiply(a: float, b: float):
    result = calc.multiply(a, b)
    return {"result": result}

@app.get("/divide/")
def divide(a: float, b: float):
    try:
        result = calc.divide(a, b)
        return {"result": result}
    except ValueError as e:
        return {"error": str(e)}

# Сложные выражения
@app.post("/set_expression/")
def set_expression(expression: str):
    calc.set_expression(expression)
    return {"expression": calc.get_expression()}

@app.get("/current_expression/")
def current_expression():
    return {"expression": calc.get_expression()}

@app.get("/execute/")
def execute():
    try:
        result = calc.execute()
        return {"expression": calc.get_expression(), "result": result}
    except ValueError as e:
        return {"error": str(e)}

@app.post("/evaluate/")
def evaluate(expression: str):
    try:
        result = calc.evaluate_expression(expression)
        return {"expression": expression, "result": result}
    except ValueError as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
