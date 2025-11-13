from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

root_path = "/user/my/proxy/8080"
#root_path = ""
app = FastAPI(root_path=root_path)

# Mount static files directory
app.mount(
    "/static",
    StaticFiles(
        directory="/Users/alexanderpevzner/Documents/dataroots/test-fastapi/static",
        html=True,
    ),
    name="webapp_static_folder",
)

@app.get("/api/hello")
async def hello(request: Request):
    """API endpoint that returns JSON"""
    return {"message": "Hello from FastAPI!", "status": "success", "path": request.url.path}
