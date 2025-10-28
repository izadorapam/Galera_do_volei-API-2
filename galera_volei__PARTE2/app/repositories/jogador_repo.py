from typing import Optional, List

class JogadorRepository:
    def __init__(self):
        self._jogadores = []
        self._counter = 1

    def criar(self, jogador_dict: dict) -> dict:
        jogador_dict['id'] = self._counter
        self._jogadores.append(jogador_dict)
        self._counter += 1
        return jogador_dict

    def get(self, jogador_id: int) -> Optional[dict]:
        for j in self._jogadores:
            if j['id'] == jogador_id:
                return j
        return None

    def listar(self) -> List[dict]:
        return list(self._jogadores)
