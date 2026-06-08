import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        app = "app.app:app", # inside app folder, app file run app 
        host = "0.0.0.0",
        port = 8001,
        reload = True,
    )