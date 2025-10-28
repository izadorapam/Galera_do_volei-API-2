from fastapi import HTTPException
from typing import Dict

class PartidaService:
    def __init__(self, repo, jogador_repo):
        self.repo = repo
        self.jogador_repo = jogador_repo

    def criar_partida(self, partida_data: Dict):
        if not partida_data.get('local') or not partida_data.get('data'):
            raise HTTPException(status_code=400, detail='Local e data são obrigatórios')
        return self.repo.criar(partida_data)

    def listar(self):
        return self.repo.listar()

    def solicitar_adesao(self, partida_id: int, jogador_id: int):
        jogador = self.jogador_repo.get(jogador_id)
        if not jogador:
            raise HTTPException(status_code=400, detail='Jogador não encontrado')
        try:
            return self.repo.solicitar_adesao(partida_id, jogador_id)
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def aprovar_adesao(self, partida_id: int, jogador_id: int, status: str):
        if status not in ['Aprovado', 'Rejeitado']:
            raise HTTPException(status_code=400, detail='Status inválido')
        try:
            resultado = self.repo.aprovar_adesao(partida_id, jogador_id, status)
            return {'mensagem': 'Jogador aprovado' if status=='Aprovado' else 'Jogador rejeitado'}
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def desistir(self, partida_id: int, jogador_id: int):
        try:
            return self.repo.desistir(partida_id, jogador_id)
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def encerrar(self, partida_id: int):
        try:
            return self.repo.encerrar(partida_id)
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))
