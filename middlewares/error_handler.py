async def http_exception_handler(request: Request, exc):
#   - async — FastAPI is asynchronous (we'll talk more about this later). For now just know    
#   that functions dealing with requests need async.
#   - request — the incoming HTTP request object
#   - exc — the exception that was raised (contains status_code and detail)
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail}
    )
#   - JSONResponse — manually builds and returns a JSON response
#   - exc.status_code — the error code (like 404, 500)
#   - exc.detail — the error message you passed when raising the exception
async def generic_exception_handler(request: Request, exc):
    return JSONResponse(
        status_code=500,
        content={"message": "Internal server error"}
    )