
# api/erros.py
# Tratamento dos erros da API

from fastapi import HTTPException


# Erro 403 - Usuário sem permissão
def proibido(mensagem="Você não tem permissão para realizar esta ação."):
    return HTTPException(
        status_code=403,
        detail=mensagem
    )


# Erro 404 - Produto ou informação não encontrada
def nao_encontrado(mensagem="Não encontrado."):
    return HTTPException(
        status_code=404,
        detail=mensagem
    )


# Erro 422 - Operação não permitida
def recusado(mensagem="Operação não permitida."):
    return HTTPException(
        status_code=422,
        detail=mensagem
    )
