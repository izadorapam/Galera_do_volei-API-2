from fastapi import FastAPI
from app.controllers import jogador_controller, partida_controller, convite_controller, ranking_controller, auth_controller

app = FastAPI(
    title="Galera do Vôlei API",
    version="1.0.0",
    description="API para organização de partidas e comunidade Galera do Vôlei"
)

app.include_router(jogador_controller.router)
app.include_router(partida_controller.router)
app.include_router(convite_controller.router)
app.include_router(auth_controller.router)
app.include_router(ranking_controller.router)

@app.get("/", tags=["root"])
def home():
    return {"mensagem": "API Galera do Vôlei rodando!"}

