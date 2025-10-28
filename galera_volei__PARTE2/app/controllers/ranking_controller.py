from fastapi import APIRouter, status

router = APIRouter(prefix="/ranking", tags=["Ranking"])

@router.get('/organizadores', status_code=status.HTTP_200_OK)
def ranking_organizadores():
    # Exemplo estático; em produção, agregaria avaliações
    return [{ 'organizador': 'Carlos', 'media': 4.7 }]
