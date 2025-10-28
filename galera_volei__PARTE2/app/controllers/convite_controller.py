
from fastapi import APIRouter, status, Path, Depends
from app.schemas.convite_schema import ConviteCreate, AceitarConvite
from app.repositories.convite_repo import ConviteRepository
from app.services.convite_service import ConviteService
from app.deps import get_convite_repo
from app.controllers.auth_controller import get_current_user

router = APIRouter(prefix="/convites", tags=["Convites"])
# repository injected via Depends
def get_service(repo: ConviteRepository = Depends(get_convite_repo)):
    return ConviteService(repo)

@router.post("/", status_code=status.HTTP_201_CREATED)
def enviar_convite(convite: ConviteCreate, svc: ConviteService = Depends(get_service), user: dict = Depends(get_current_user)):
    # require authentication to send invites
    return svc.enviar_convite(convite.dict())

@router.post("/{token}/aceitar", status_code=status.HTTP_201_CREATED)
def aceitar_convite(token: str = Path(...), convidado: AceitarConvite = None, svc: ConviteService = Depends(get_service)):
    return svc.aceitar(token, convidado.dict())
