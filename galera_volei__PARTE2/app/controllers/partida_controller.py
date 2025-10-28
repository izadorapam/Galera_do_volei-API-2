
from fastapi import APIRouter, status, Depends
from app.schemas.partida_schema import PartidaCreate
from app.services.partida_service import PartidaService
from app.deps import get_partida_repo
from app.controllers.auth_controller import get_current_user

router = APIRouter(prefix='/partidas', tags=['Partidas'])

def get_service(repo = Depends(get_partida_repo)):
    return PartidaService(repo)

@router.post('/', status_code=status.HTTP_201_CREATED)
def criar_partida(payload: PartidaCreate, svc: PartidaService = Depends(get_service), user: dict = Depends(get_current_user)):
    return svc.criar(payload.dict())

@router.get('/', status_code=status.HTTP_200_OK)
def listar_partidas(svc: PartidaService = Depends(get_service)):
    return svc.listar()
