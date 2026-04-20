from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Project": "Graine d'Or", "Status": "Online", "System": "Ubuntu-Lifebook"}