
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from datetime import timedelta
from app.core import security
from app.core.security import get_password_hash, verify_password, create_access_token
from app.repositories.jogador_repo import JogadorRepository

router = APIRouter(prefix='/auth', tags=['Auth'])

class RegisterIn(BaseModel):
    username: str
    password: str
    nome: str = None

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

# simple in-memory users store
_users = {}

@router.post('/register', status_code=status.HTTP_201_CREATED)
def register(payload: RegisterIn):
    if payload.username in _users:
        raise HTTPException(status_code=400, detail='Usuário já existe')
    hashed = get_password_hash(payload.password)
    user = {'username': payload.username, 'hashed_password': hashed, 'nome': payload.nome}
    _users[payload.username] = user
    return {'username': payload.username, 'nome': payload.nome}

@router.post('/login', response_model=TokenOut)
def login(form_data: RegisterIn):
    user = _users.get(form_data.username)
    if not user or not verify_password(form_data.password, user['hashed_password']):
        raise HTTPException(status_code=401, detail='Credenciais inválidas')
    access_token = create_access_token({'sub': user['username']}, expires_delta=timedelta(minutes=60))
    return {'access_token': access_token}

# dependency to get current user from token
from fastapi import Security, Request
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = security.oauth2_scheme

def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = security.decode_access_token(token)
    username = payload.get('sub')
    if username is None or username not in _users:
        raise HTTPException(status_code=401, detail='Usuário inválido')
    return _users[username]
