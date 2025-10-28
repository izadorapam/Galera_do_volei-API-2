
from fastapi import Depends
from app.repositories.jogador_repo import JogadorRepository
from app.repositories.partida_repo import PartidaRepository
from app.repositories.convite_repo import ConviteRepository

_jog_repo = JogadorRepository()
_part_repo = PartidaRepository()
_conv_repo = ConviteRepository()

def get_jogador_repo():
    return _jog_repo

def get_partida_repo():
    return _part_repo

def get_convite_repo():
    return _conv_repo
