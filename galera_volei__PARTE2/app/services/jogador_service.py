from typing import Dict, List
from app.repositories.abstract_repo import IJogadorRepository
from .exceptions import DomainException

class JogadorService:
    def __init__(self, repo: IJogadorRepository):
        self.repo = repo

    def criar_jogador(self, jogador_data: Dict) -> Dict:
        if jogador_data.get('idade', 0) < 10:
            raise DomainException('Jogador deve ter no mínimo 10 anos')

        sexo = jogador_data.get('sexo')
        if sexo not in ['Masculino', 'Feminino', 'M', 'F']:
            raise DomainException('Sexo inválido')

        return self.repo.criar(jogador_data)

    def listar(self) -> List[Dict]:
        return self.repo.listar()