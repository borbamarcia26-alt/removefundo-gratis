from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from rembg import remove, new_session
from PIL import Image
from io import BytesIO
import os

app = FastAPI(title="RemoveFundo Gratis")
# O modelo é carregado uma vez para evitar recarregá-lo em cada pedido.
session = new_session("u2net")

@app.post("/api/remove-background")
async def remove_background(image: UploadFile = File(...)):
    allowed = {"image/png", "image/jpeg", "image/webp"}
    if image.content_type not in allowed:
        raise HTTPException(status_code=400, detail="Formato não permitido. Envie PNG, JPG ou WebP.")
    data = await image.read()
    if len(data) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="A imagem ultrapassa o limite de 10 MB.")
    try:
        # Verifica se o arquivo é uma imagem válida antes do processamento.
        Image.open(BytesIO(data)).verify()
        output = remove(data, session=session)
        return Response(content=output, media_type="image/png",
                        headers={"Content-Disposition": 'attachment; filename="imagem-sem-fundo.png"'})
    except Exception:
        raise HTTPException(status_code=422, detail="Não foi possível processar esta imagem.")

app.mount("/", StaticFiles(directory="static", html=True), name="static")
