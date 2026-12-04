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

@app.delete("/vazifalar/{raqam}")
def ochirish(raqam: int):
    if raqam < 1 or raqam > len(vazifalar):
        return {"xabar": "Бундай вазифа йўқ"}
    vazifalar.pop(raqam - 1)
    return {"xabar": "Ўчирилди"}
