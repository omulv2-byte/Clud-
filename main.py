from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pathlib import Path
import random

app = FastAPI()

HELLOS = [
    "Hello Clud!",
    "HELLO CLUD!!",
    "Hey there, Clud!",
    "Greetings, Clud!",
    "Yo, Clud!",
    "Sup Clud!",
    "Howdy, Clud!",
    "Ahoy, Clud!",
    "Salutations, Clud!",
    "What's up, Clud?!",
    "Hola, Clud!",
    "Bonjour, Clud!",
    "Ciao, Clud!",
    "Oi, Clud!",
    "G'day, Clud!",
]


@app.get("/api/hello")
def get_hello():
    return JSONResponse({"message": random.choice(HELLOS)})


@app.get("/api/shower")
def get_shower():
    count = random.randint(5, 15)
    return JSONResponse({"messages": random.choices(HELLOS, k=count)})


@app.get("/", response_class=HTMLResponse)
def index():
    return Path("static/index.html").read_text()


app.mount("/static", StaticFiles(directory="static"), name="static")
