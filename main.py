import requests
from fastapi import FastAPI, Form, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/challenge/{bot_name}")
def create_challenge(bot_name: str, authorization: str = Header(None), rated: str = Form(...), clock_limit: str = Form(alias="clock.limit"), clock_increment: str = Form(alias="clock.increment"), color: str = Form(...)):
    url = f"https://lishogi.org/api/challenge/{bot_name}"
    headers = {"Authorization": authorization}
    data = {
        "rated": rated,
        "clock.limit": clock_limit,
        "clock.increment": clock_increment,
        "color": color
    }
    response = requests.post(url, headers=headers, data=data)
    return response.json()

@app.post("/api/board/game/{game_id}/move/{usi}")
def make_move(game_id: str, usi: str, authorization: str = Header(None)):
    url = f"https://lishogi.org/api/board/game/{game_id}/move/{usi}"
    headers = {"Authorization": authorization}
    response = requests.post(url, headers=headers)
    return response.json()

@app.get("/api/board/game/stream/{game_id}")
def stream_game(game_id: str, authorization: str = Header(None)):
    url = f"https://lishogi.org/api/board/game/stream/{game_id}"
    headers = {"Authorization": authorization}
    
    def r_stream():
        r = requests.get(url, headers=headers, stream=True)
        for line in r.iter_lines():
            if line:
                yield line.decode('utf-8') + "\n"

    return StreamingResponse(r_stream(), media_type="text/event-stream")
