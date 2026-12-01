"""API FastAPI para conferir respostas das questões do Projeto_Ishikawa.

Execute com: uvicorn api_ishikawa:app --reload
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Corretor de códigos - Projeto Ishikawa",
    description="Recebe os resultados produzidos pelo código do aluno e os compara com os esperados.",
    version="1.0.0",
)

# Casos de teste reconstruídos a partir da ideia descrita em Projeto_Ishikawa.py.
# Cada par contém os argumentos e o resultado esperado.
QUESTOES = {
    "questao1": {
        "descricao": "Soma dois números",
        "casos": [
            {"entrada": [1, 2], "esperado": 3},
            {"entrada": [45, 3], "esperado": 48},
        ],
    },
    "questao2": {
        "descricao": "Concatena duas strings",
        "casos": [
            {"entrada": ["Hello World", "!"], "esperado": "Hello World!"},
            {"entrada": ["!@#$#@", "!"], "esperado": "!@#$#@!"},
        ],
    },
}


class Resposta(BaseModel):
    questao: str
    resultados: list[str | int | float | bool | None]


@app.get("/")
def inicio():
    return {"mensagem": "Corretor do Projeto Ishikawa", "documentacao": "/docs"}


@app.get("/questoes")
def listar_questoes():
    """Lista os casos de teste disponíveis para orientar a implementação."""
    return QUESTOES


@app.get("/questoes/{numero}")
def obter_questao(numero: int):
    """Retorna uma questão escolhida pelo número, como GET /questoes/1."""
    questao_id = f"questao{numero}"
    questao = QUESTOES.get(questao_id)
    if questao is None:
        raise HTTPException(status_code=404, detail="Questão não encontrada")
    return {"numero": numero, **questao}


@app.post("/corrigir")
def corrigir(resposta: Resposta):
    """Compara os resultados enviados com os resultados esperados da questão."""
    questao = QUESTOES.get(resposta.questao)
    if questao is None:
        raise HTTPException(status_code=404, detail="Questão não encontrada")

    casos = questao["casos"]
    if len(resposta.resultados) != len(casos):
        raise HTTPException(
            status_code=422,
            detail=f"Envie exatamente {len(casos)} resultados para {resposta.questao}",
        )

    verificacoes = [
        {
            "entrada": caso["entrada"],
            "esperado": caso["esperado"],
            "recebido": recebido,
            "correto": recebido == caso["esperado"],
        }
        for caso, recebido in zip(casos, resposta.resultados)
    ]
    corretos = sum(item["correto"] for item in verificacoes)
    return {
        "questao": resposta.questao,
        "corretos": corretos,
        "total": len(casos),
        "aprovado": corretos == len(casos),
        "verificacoes": verificacoes,
    }
