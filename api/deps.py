
# api/deps.py
# Identifica quem está logado na API

from typing import Annotated

from fastapi import Header, Depends, HTTPException

from usuarios import repositorio as repo


# Verifica o usuário que está logado
def obter_usuario(
    authorization: str = Header(default=None)
):

    # Verifica se o token foi enviado
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Token não informado."
        )

    # Verifica o formato do token
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Token inválido."
        )

    # Pega somente o token
    token = authorization.replace("Bearer ", "", 1)

    # Procura o usuário conectado
    usuario = repo.controle_acesso().usuario_logado(token)

    # Verifica se o usuário existe
    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido ou expirado."
        )

    return usuario


# Dependência utilizada nas rotas
UsuarioAtual = Annotated[
    object,
    Depends(obter_usuario)
]
