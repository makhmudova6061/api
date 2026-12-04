from fastapi import FastAPI

app = FastAPI()
vazifalar = []


@app.get("/vazifalar")
def korish():
    return vazifalar


@app.post("/vazifalar")
def qoshish(nomi: str):
    vazifalar.append(nomi)
    return {"xabar": "Қўшилди"}
