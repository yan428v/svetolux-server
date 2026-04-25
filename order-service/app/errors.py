from fastapi import FastAPI, HTTPException, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


_DEFAULT_CODES: dict[int, str] = {
    400: "BAD_REQUEST",
    401: "UNAUTHORIZED",
    404: "NOT_FOUND",
    409: "CONFLICT",
    422: "VALIDATION_ERROR",
    500: "INTERNAL_ERROR",
    502: "BAD_GATEWAY",
}


def _payload(message: str, code: str) -> dict[str, str]:
    return {"error": message, "code": code}


async def _http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    detail: object = exc.detail
    if isinstance(detail, dict) and "error" in detail and "code" in detail:
        return JSONResponse(status_code=exc.status_code, content=detail)
    message: str = str(detail) if detail is not None else "Error"
    code: str = _DEFAULT_CODES.get(exc.status_code, "ERROR")
    return JSONResponse(status_code=exc.status_code, content=_payload(message, code))


async def _validation_exception_handler(
    _: Request, exc: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content=jsonable_encoder(
            {
                "error": "Validation failed",
                "code": "VALIDATION_ERROR",
                "details": exc.errors(),
            }
        ),
    )


async def _unhandled_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content=_payload(f"Internal server error: {exc}", "INTERNAL_ERROR"),
    )


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(HTTPException, _http_exception_handler)
    app.add_exception_handler(RequestValidationError, _validation_exception_handler)
    app.add_exception_handler(Exception, _unhandled_exception_handler)
