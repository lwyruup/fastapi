from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/users", tags=["Usersss"], summary="Get your users!")
async def get_users():
    return [{"id": 1, "name": "Artem"}]

if __name__ == "__main__":
    uvicorn.run("main4:app", host="0.0.0.0")