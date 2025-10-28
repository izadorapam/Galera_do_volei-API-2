from typing import List, Optional

class ConviteRepository:
    def __init__(self):
        self._convites = {}
        self._counter = 1

    def criar(self, convite_dict: dict) -> dict:
        token = f"token-{self._counter}"
        convite_dict['token'] = token
        convite_dict['id'] = self._counter
        self._convites[token] = convite_dict
        self._counter += 1
        return convite_dict

    def aceitar(self, token: str, convidado: dict) -> dict:
        if token not in self._convites:
            raise KeyError('Token inválido')
        c = self._convites[token]
        # Simula criação de jogador ao aceitar
        jogador = {
            'id': 999 + c['id'],
            'nome': convidado['nome'],
            'sexo': convidado['sexo'],
            'idade': convidado.get('idade', 18),
            'categoria': 'Livre'
        }
        return jogador
