
from fastapi import APIRouter, status, Depends
from app.schemas.jogador_schema import JogadorCreate
from app.services.jogador_service import JogadorService
from app.deps import get_jogador_repo

router = APIRouter(prefix='/jogadores', tags=['Jogadores'])

def get_service(repo = Depends(get_jogador_repo)):
    return JogadorService(repo)

@router.post('/', status_code=status.HTTP_201_CREATED)
def criar_jogador(payload: JogadorCreate, svc: JogadorService = Depends(get_service)):
    return svc.criar(payload.dict())

@router.get('/', status_code=status.HTTP_200_OK)
def listar_jogadores(svc: JogadorService = Depends(get_service)):
    return svc.listar()
