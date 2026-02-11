from fastapi import FastAPI                     # Web framework for building the API
from fastapi.responses import FileResponse      # Used to return HTML files
from fastapi.staticfiles import StaticFiles     # Serve static files (HTML, CSS, JS)
from pydantic import BaseModel                  # Validate and structure request data

# Create FastAPI app
app = FastAPI()

# Serve static files under /static
app.mount("/static", StaticFiles(directory="static"), name="static")

# Homepage route -> returns index.html
@app.get("/")
def read_index():
    return FileResponse("static/index.html")

# Define expected request body (JSON must contain "code" as string)
class CodeInput(BaseModel):
    code: str

# Handle refactor request
@app.post("/refactor")
def refactor_code(data: CodeInput):
    return {"refactored_code": "Refactored Code\n\n" + data.code}


if __name__ == "__main__":
    import uvicorn  # Server that runs the FastAPI app
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

