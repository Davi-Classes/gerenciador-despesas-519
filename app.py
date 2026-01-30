import despesas
from fastapi import FastAPI


app = FastAPI()


@app.get('/despesas')
def listar_despesas():
    return despesas.listar()
