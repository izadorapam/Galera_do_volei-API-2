from typing import List, Optional

class PartidaRepository:
    def __init__(self):
        self._partidas = []
        self._counter = 1
        # adesoes stored as {partida_id: {jogador_id: 'Pendente'/'Aprovado'/'Rejeitado'}}
        self._adesoes = {}

    def criar(self, partida_dict: dict) -> dict:
        partida_dict['id'] = self._counter
        partida_dict['situacao'] = 'Nova'
        self._partidas.append(partida_dict)
        self._adesoes[self._counter] = {}
        self._counter += 1
        return partida_dict

    def listar(self) -> List[dict]:
        return list(self._partidas)

    def get(self, partida_id: int) -> Optional[dict]:
        for p in self._partidas:
            if p['id'] == partida_id:
                return p
        return None

    def solicitar_adesao(self, partida_id: int, jogador_id: int) -> dict:
        if partida_id not in self._adesoes:
            raise KeyError('Partida não encontrada')
        self._adesoes[partida_id][jogador_id] = 'Pendente'
        return {'partida_id': partida_id, 'jogador_id': jogador_id, 'status': 'Pendente'}

    def aprovar_adesao(self, partida_id: int, jogador_id: int, status: str) -> dict:
        if partida_id not in self._adesoes or jogador_id not in self._adesoes[partida_id]:
            raise KeyError('Adesão não encontrada')
        self._adesoes[partida_id][jogador_id] = status
        return {'partida_id': partida_id, 'jogador_id': jogador_id, 'status': status}

    def desistir(self, partida_id: int, jogador_id: int) -> dict:
        if partida_id not in self._adesoes or jogador_id not in self._adesoes[partida_id]:
            raise KeyError('Adesão não encontrada')
        del self._adesoes[partida_id][jogador_id]
        return {'mensagem': 'Jogador retirado da partida'}

    def encerrar(self, partida_id: int) -> dict:
        p = self.get(partida_id)
        if not p:
            raise KeyError('Partida não encontrada')
        p['situacao'] = 'Encerrada'
        return p
