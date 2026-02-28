from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.faq_service import generate_faq

app = FastAPI()

templates = Jinja2Templates(directory="templates")

class TextInput(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate-faq")
def create_faq(input_data: TextInput):
    faq_result = generate_faq(input_data.text)
    return {"faq": faq_result}