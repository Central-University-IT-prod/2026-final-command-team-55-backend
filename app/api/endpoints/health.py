from fastapi import APIRouter, status

router = APIRouter()


@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """
    Эндпоинт для проверки жизнеспособности приложения (Health Check).
    Docker будет обращаться сюда, чтобы понять, готов ли контейнер принимать трафик.
    """
    return {"status": "ok"}
