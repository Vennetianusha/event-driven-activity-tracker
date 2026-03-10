from fastapi import Request
from fastapi.responses import JSONResponse
import time

# store request timestamps for each IP
request_logs = {}

RATE_LIMIT = 50
WINDOW_SIZE = 60  # seconds


async def rate_limiter(request: Request, call_next):

    client_ip = request.client.host
    current_time = time.time()

    if client_ip not in request_logs:
        request_logs[client_ip] = []

    # remove old requests outside window
    request_logs[client_ip] = [
        t for t in request_logs[client_ip]
        if current_time - t < WINDOW_SIZE
    ]

    if len(request_logs[client_ip]) >= RATE_LIMIT:

        retry_after = WINDOW_SIZE - (current_time - request_logs[client_ip][0])

        return JSONResponse(
            status_code=429,
            content={"error": "Too many requests"},
            headers={"Retry-After": str(int(retry_after))}
        )

    request_logs[client_ip].append(current_time)

    response = await call_next(request)

    return response