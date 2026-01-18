from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f" WS CONNECTED | total={len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f"WS DISCONNECTED | total={len(self.active_connections)}")

    async def broadcast_telemetry(self, message: dict):
        for ws in self.active_connections:
            await ws.send_json(message)

    async def broadcast_alert(self, message: dict):
        for ws in self.active_connections:
            await ws.send_json(message)


manager = ConnectionManager()
