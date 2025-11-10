from fastapi import APIRouter, UploadFile, Form
import os
from app.database import get_db

router = APIRouter(prefix="/upload", tags=["upload"])

@router.post("/")
async def upload_ponto(
    cpf: str = Form(...),
    nascimento: str = Form(...),
    mes: str = Form(...),
    arquivo: UploadFile = None
):
    pasta = f"data/pdfs/{mes}"
    os.makedirs(pasta, exist_ok=True)

    caminho = f"{pasta}/{cpf}_{nascimento}.pdf"

    with open(caminho, "wb") as f:
        f.write(await arquivo.read())

    db = get_db()
    db.execute(
        "INSERT INTO funcionarios (cpf, nascimento, mes, arquivo) VALUES (?, ?, ?, ?)",
        (cpf, nascimento, mes, caminho)
    )
    db.commit()

    return {"status": "ok", "file": caminho}
