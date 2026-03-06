from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from .streaming import generate_stream

app = FastAPI()


@app.get("/")
def home():
    return {"status": "camera server running"}


@app.get("/video")
def video():

    return StreamingResponse(
        generate_stream(), media_type="multipart/x-mixed-replace; boundary=frame"
    )
