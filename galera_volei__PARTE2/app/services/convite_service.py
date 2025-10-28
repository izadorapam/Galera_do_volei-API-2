from fastapi import HTTPException

class ConviteService:
    def __init__(self, repo):
        self.repo = repo

    def enviar_convite(self, convite_data):
        return self.repo.criar(convite_data)

    def aceitar(self, token: str, convidado):
        try:
            return self.repo.aceitar(token, convidado)
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))
