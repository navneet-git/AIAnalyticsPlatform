from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    FileTooLargeException,
    InvalidFileTypeException,
)

from app.core.exceptions import (
    FileNotFoundException,
)

async def invalid_file_type_handler(
    request: Request,
    exc: InvalidFileTypeException,
):
    return JSONResponse(
        status_code=400,
        content={
            "error": "INVALID_FILE_TYPE",
            "message": str(exc),
        },
    )


async def file_too_large_handler(
    request: Request,
    exc: FileTooLargeException,
):
    return JSONResponse(
        status_code=413,
        content={
            "error": "FILE_TOO_LARGE",
            "message": str(exc),
        },
    )

async def file_not_found_handler(
    request: Request,
    exc: FileNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={
            "error": "FILE_NOT_FOUND",
            "message": str(exc),
        },
    )