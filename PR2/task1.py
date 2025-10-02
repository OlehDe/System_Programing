from typing import MutableMapping, Any, Callable, Awaitable

Scope = MutableMapping[str, Any]
Message = MutableMapping[str, Any]
Receive = Callable[[], Awaitable[Message]]
Send = Callable[[Message], Awaitable[None]]

total_connections = 0

async def handle_lifespan(scope: Scope, receive: Receive, send: Send) -> None:
    while True:
        message = await receive()
        if message["type"] == "lifespan.startup":
            print("🔄 Lifespan startup")
            await send({"type": "lifespan.startup.complete"})
        elif message["type"] == "lifespan.shutdown":
            print("🛑 Lifespan shutdown")
            await send({"type": "lifespan.shutdown.complete"})
            return

async def handle_http(scope: Scope, receive: Receive, send: Send) -> None:
    event = await receive()
    if event["type"] == "http.request":
        print("📩 Отримано HTTP запит")

        await send(
            {
                "type": "http.response.start",
                "status": 200,
                "headers": [
                    (b"content-type", b"text/plain"),
                ],
            }
        )
        await send(
            {
                "type": "http.response.body",
                "body": b"Hello, ASGI world!",
            }
        )

async def app(scope: Scope, receive: Receive, send: Send) -> None:
    global total_connections
    total_connections += 1
    current_connection = total_connections
    print(f"🔗 Connection {current_connection}: Scope: {scope}")

    if scope["type"] == "lifespan":
        await handle_lifespan(scope, receive, send)
    elif scope["type"] == "http":
        await handle_http(scope, receive, send)

    print(f"✅ Connection {current_connection}: Completed")

def main():
    import uvicorn

    uvicorn.run(
        app,
        port=5000,
        log_level="info",
        use_colors=False,
    )

if __name__ == "__main__":
    main()
