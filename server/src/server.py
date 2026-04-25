import uvicorn
from fastapi import FastAPI

from config import settings_server

from users import router as users_router
from labels import router as labels_router




app = FastAPI()
app.include_router(users_router)
app.include_router(labels_router)


if __name__ == "__main__":
	uvicorn.run(app="server:app", host=settings_server.IP_ADDRESS, port=settings_server.PORT, reload=settings_server.DEBUG)
