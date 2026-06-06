from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ParamsEscola(BaseModel):
    escola: str = "keynesiana"
    G: float = 300
    T: float = 200
    M: float = 1000
    c0: float = 100
    c1: float = 0.75
    I0: float = 200
    b: float = 50
    k: float = 0.5
    h: float = 100
    Yn: float = 1200

@router.post("/analise")
def analisar_escola(p: ParamsEscola):
    multiplicador = 1 / (1 - p.c1)
    Y_keynes = multiplicador * (p.c0 - p.c1*p.T + p.I0 + p.G)

    return {
        "escola": p.escola,
        "Y_equilibrio": Y_keynes,
        "multiplicador": multiplicador,
        "Yn": p.Yn,
        "hiato": Y_keynes - p.Yn,
    }
