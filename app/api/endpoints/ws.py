from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.utils.ws_manager import manager
from app.core.security import decode_access_token
from app.core.database import get_db
from app.services.user import get_user_by_email

router = APIRouter()


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, db: AsyncSession = Depends(get_db)):
    await websocket.accept()

    try:
        # Ожидаем первое сообщение для авторизации
        auth_msg = await websocket.receive_json()
        token = auth_msg.get("token")

        if not token:
            await websocket.close(code=1008)
            return

        payload = decode_access_token(token)
        if not payload or not payload.get("sub"):
            await websocket.close(code=1008)
            return

        user = await get_user_by_email(db, email=payload["sub"])
        if not user:
            await websocket.close(code=1008)
            return

        await manager.connect(websocket, user.id)
        await websocket.send_json({"message": "Successfully authenticated"})

        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"Echo: {data}", user.id)

    except WebSocketDisconnect:
        # Здесь можно получить user.id, если он был авторизован, и отключить
        if 'user' in locals() and user:
            manager.disconnect(user.id)
