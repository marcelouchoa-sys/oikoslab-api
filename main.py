from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import islmbp, funcoes, escolas

app = FastAPI(title="OikosLab API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://oikoslab.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(islmbp.router, prefix="/islmbp", tags=["IS-LM-BP"])
app.include_router(funcoes.router, prefix="/funcoes", tags=["Funcoes"])
app.include_router(escolas.router, prefix="/escolas", tags=["Escolas"])

@app.get("/")
def root():
    return {"status": "ok", "projeto": "OikosLab API"}
