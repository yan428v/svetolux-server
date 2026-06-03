import httpx
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse


async def proxy(
    client: httpx.AsyncClient,
    method: str,
    url: str,
    content: bytes | None,
    params: dict[str, str] | None,
) -> JSONResponse:
    try:
        response: httpx.Response = await client.request(
            method,
            url,
            content=content,
            params=params,
            headers={"Content-Type": "application/json"} if content else None,
        )
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail={
                "error": f"Upstream service unreachable: {exc}",
                "code": "UPSTREAM_UNAVAILABLE",
            },
        ) from exc

    body: object | None = response.json() if response.content else None
    return JSONResponse(status_code=response.status_code, content=body)
