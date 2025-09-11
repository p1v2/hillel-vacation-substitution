from fastapi import Request, HTTPException, Response


users = [
    {
        "username": "admin",
        "previliges": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "routers": ["students", "marks"],
    },
    {
        "username": "partner",
        "previliges": ["GET"],
        "routers": ["students"],
    }
]


async def auth_middleware(request: Request, call_next):
    username = request.query_params.get("username")

    if username not in [user["username"] for user in users]:
        return Response(status_code=401, content="Unauthorized")
    
    user = next(user for user in users if user["username"] == username)

    if request.method.upper() not in user["previliges"]:
        return Response(status_code=403, content="Forbidden")
    
    if request.url.path.split("/")[1] not in user["routers"]:
        return Response(status_code=403, content="Forbidden")

    return await call_next(request)
