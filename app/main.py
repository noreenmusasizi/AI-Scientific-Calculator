import re

import sympy as sp
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.engine.calculator import CalculatorEngine


app = FastAPI(
    title="AI Scientific Calculator",
    description="A scientific calculator with an extensible AI architecture.",
    version="0.1.0",
)

calculator = CalculatorEngine()


ALLOWED_FUNCTIONS = {
    "sin", "cos", "tan", "sec", "csc", "cot",
    "asin", "acos", "atan", "asec", "acsc", "acot",
    "sinh", "cosh", "tanh", "asinh", "acosh", "atanh",
    "sqrt", "log", "ln", "exp", "abs", "factorial",
}

ALLOWED_CONSTANTS = {"pi", "E"}
ALLOWED_VARIABLES = {"A", "B", "C", "D", "E", "F", "X", "Y", "M", "Ans"}

ALLOWED_IDENTIFIERS = (
    ALLOWED_FUNCTIONS
    | ALLOWED_CONSTANTS
    | ALLOWED_VARIABLES
)


class CalculationRequest(BaseModel):
    expression: str = Field(min_length=1, max_length=200)


class MemoryRequest(BaseModel):
    memory_register: str = Field(
        min_length=1,
        max_length=1,
        alias="register",
    )
    value: float


class MemoryRegisterRequest(BaseModel):
    memory_register: str = Field(
        min_length=1,
        max_length=1,
        alias="register",
    )


def validate_expression(expression: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9_+\-*/().^%=,\s]+", expression):
        raise ValueError("Expression contains unsupported characters.")

    identifiers = re.findall(r"[A-Za-z_][A-Za-z_0-9]*", expression)

    for identifier in identifiers:
        if identifier not in ALLOWED_IDENTIFIERS:
            raise ValueError(f"Unsupported identifier: {identifier}")


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/calculate")
def calculate(request: CalculationRequest):
    try:
        validate_expression(request.expression)

        result = calculator.submit_expression(request.expression)

        return {
            "expression": request.expression,
            "result": str(result),
            "display": calculator.format_result(result),
        }

    except (ValueError, TypeError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error


@app.get("/api/settings")
def settings():
    return calculator.get_modes()


@app.get("/api/history")
def history():
    records = calculator.get_history()

    return [
        {
            "expression": record["expression"],
            "result": str(record["result"]),
        }
        for record in records
    ]



@app.get("/api/memory")
def memory():
    values = calculator.get_memory()

    return {
        key: str(value)
        for key, value in values.items()
    }

@app.post("/api/memory/store")
def store_memory(request: MemoryRequest):
    try:
        value = calculator.store_memory(
            request.memory_register,
            request.value,
        )
        return {
            "register": request.memory_register.upper(),
            "value": str(value),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/api/memory/recall")
def recall_memory(request: MemoryRegisterRequest):
    try:
        value = calculator.recall_memory(request.memory_register)
        return {
            "register": request.memory_register.upper(),
            "value": str(value),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/api/memory/add")
def add_memory(request: MemoryRequest):
    try:
        value = calculator.add_memory(
            request.value,
            request.memory_register,
        )
        return {
            "register": request.memory_register.upper(),
            "value": str(value),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/api/memory/subtract")
def subtract_memory(request: MemoryRequest):
    try:
        value = calculator.subtract_memory(
            request.value,
            request.memory_register,
        )
        return {
            "register": request.memory_register.upper(),
            "value": str(value),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/api/memory/clear")
def clear_memory(request: MemoryRegisterRequest):
    try:
        value = calculator.clear_memory(request.memory_register)
        return {
            "register": request.memory_register.upper(),
            "value": str(value),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/api/memory/clear-all")
def clear_all_memory():
    values = calculator.clear_all_memory()
    return {
        key: str(value)
        for key, value in values.items()
    }

class SettingsRequest(BaseModel):
    angle_mode: str | None = None
    display_mode: str | None = None
    decimal_places: int | None = Field(default=None, ge=0, le=15)
    calculation_mode: str | None = None


@app.get("/api/settings")
def settings():
    return calculator.get_modes()


@app.put("/api/settings")
def update_settings(request: SettingsRequest):
    try:
        if request.angle_mode is not None:
            calculator.set_angle_mode(request.angle_mode)

        if request.display_mode is not None:
            calculator.set_display_mode(request.display_mode)

        if request.decimal_places is not None:
            calculator.set_decimal_places(request.decimal_places)

        if request.calculation_mode is not None:
            from app.engine.modes import modes
            modes.set_calculation_mode(request.calculation_mode)

        return calculator.get_modes()

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error
@app.get("/")
def index():
    return FileResponse("app/static/index.html")


app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)
