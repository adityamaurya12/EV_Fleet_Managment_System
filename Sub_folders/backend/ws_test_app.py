from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    print("🔥 WS CONNECTED")
    try:
        while True:
            msg = await ws.receive_text()
            print("📩", msg)
            await ws.send_text("ok")
    except WebSocketDisconnect:
        print("❌ WS DISCONNECTED")
