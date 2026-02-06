import despesas
from fastapi import FastAPI, HTTPException, status
from schemas import DespesaIn, DespesaOut, MessageOut


app = FastAPI()


@app.get('/despesas')
def listar_despesas() -> list[DespesaOut]:
    return despesas.listar()


@app.get('/despesas/{id}')
def detalhar_despesa(id: int) -> DespesaOut:
    despesa = despesas.buscar_pelo_id(id)

    if despesa is None:
        raise HTTPException(
            detail='Despesa não encontrada.', 
            status_code=status.HTTP_404_NOT_FOUND
        )
    
    return despesa


@app.post('/despesas')
def cadastrar_despesa(body: DespesaIn) -> MessageOut:
    despesas.cadastrar(body)
    return MessageOut(message='Despesa cadastrada com sucesso.')
