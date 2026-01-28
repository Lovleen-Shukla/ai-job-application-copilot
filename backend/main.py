from fastapi import FastAPI

app= FastAPI()

@app.get("/")
def health_check():
    return {"status":"Job Agent backend running"}

@app.get("/ping")
def ping():
    return {"message":"pong"}