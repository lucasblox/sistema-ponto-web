from fastapi import APIRouter, Form, HTTPException
from fastapi.responses import FileResponse
from app.database import get_db

router = APIRouter(prefix="/consulta", tags=["consulta"])

@router.post("/")
def consultar_ponto(cpf: str = Form(...), nascimento: str = Form(...), mes: str = Form(...)):
    db = get_db()
    row = db.execute(
        "SELECT arquivo FROM funcionarios WHERE cpf=? AND nascimento=? AND mes=?",
        (cpf, nascimento, mes)
    ).fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Registro não encontrado")

    return FileResponse(path=row["arquivo"], filename=row["arquivo"])
