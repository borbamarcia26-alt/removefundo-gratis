
import os
import requests
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles

app = FastAPI()

@app.post("/api/remove-background")
def remove_background(file: UploadFile = File(...)):
    api_key = os.getenv("POOF_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="Chave da API não configurada.")

    image_bytes = file.file.read()

    if not image_bytes:
        raise HTTPException(status_code=400, detail="Nenhuma imagem enviada.")

    try:
        result = requests.post(
            "https://api.poof.bg/v1/remove",
            headers={"x-api-key": api_key},
            files={
                "file": (
                    file.filename or "imagem.png",
                    image_bytes,
                    file.content_type or "application/octet-stream"
                )
            },
            timeout=120
        )
    except requests.RequestException:
        raise HTTPException(status_code=502, detail="Erro ao conectar ao serviço de remoção.")

    if not result.ok:
        raise HTTPException(status_code=502, detail="Não foi possível remover o fundo.")

    return Response(
        content=result.content,
        media_type=result.headers.get("content-type", "image/png")
    )

app.mount("/", StaticFiles(directory="static", html=True), name="static")
