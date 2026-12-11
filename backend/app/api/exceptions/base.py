from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from sqlalchemy.exc import IntegrityError, OperationalError

from ...modules.logs.logger import logger

HTTP_CODES = {
    400: "bad_request",
    401: "unauthorized",
    403: "forbidden",
    404: "not_found",
    405: "method_not_allowed",
}


class AppError(Exception):
    status_code: int = 500
    code: str = "internal_error"
    detail: str = "Internal server error"

    def __init__(self, detail: str | None = None, **context):
        self.detail = detail or self.detail
        self.context = context
        super().__init__(self.detail)


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"


class AlreadyExistsError(AppError):
    status_code = 409
    code = "already_exists"


class BadRequestError(AppError):
    status_code = 400
    code = "bad_request"


def error_response(
    status_code: int, code: str, detail: str, errors: list[dict] | None = None
) -> JSONResponse:
    body: dict = {"code": code, "detail": detail}
    if errors is not None:
        body["errors"] = errors
    return JSONResponse(status_code=status_code, content={"error": body})


def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        if exc.status_code >= 500:
            logger.error("AppError {}: {} | {}", exc.code, exc.detail, exc.context)
        return error_response(exc.status_code, exc.code, exc.detail)

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        errors = [
            {
                "in": err["loc"][0],
                "field": ".".join(str(p) for p in err["loc"][1:]),
                "message": err["msg"],
                "type": err["type"],
            }
            for err in exc.errors()
        ]
        return error_response(422, "validation_error", "Validation failed", errors)

    @app.exception_handler(StarletteHTTPException)
    async def http_error_handler(request: Request, exc: StarletteHTTPException):
        return error_response(
            exc.status_code,
            HTTP_CODES.get(exc.status_code, "http_error"),
            str(exc.detail),
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception):
        logger.exception("Unhandled error on {} {}", request.method, request.url.path)
        return error_response(500, "internal_error", "Internal server error")

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(request: Request, exc: IntegrityError):
        logger.warning(
            "IntegrityError on {} {} : {}", request.method, request.url.path, exc.orig
        )
        return error_response(409, "conflict", "Data conflicts with existing records")

    @app.exception_handler(OperationalError)
    async def db_unavailible_handler(request: Request, exc: OperationalError):
        logger.warning("Database unavailable: {}", exc)
        return error_response(
            503, "service_unavailable", "Service temporarily unavailable"
        )
