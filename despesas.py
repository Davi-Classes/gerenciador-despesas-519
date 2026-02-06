import db
from typing import Optional
from schemas import DespesaIn, DespesaOut


def listar() -> list[DespesaOut]:
    conn = db.get_db()
    
    sql = '''
        SELECT id, nome, valor, descricao, data_pagamento, data_criacao
        FROM despesas
    '''

    with conn.cursor(dictionary=True) as cursor:
        cursor.execute(sql)
        dados = cursor.fetchall()

    conn.close()
    return [DespesaOut(**despesa) for despesa in dados]

    # return [
    #   DespesaOut(nome=despesa['nome'], valor=despesa['valor'], ...) 
    #   for despesa in dados
    # ]


def buscar_pelo_id(id: int) -> Optional[DespesaOut]:
    conn = db.get_db()

    sql = '''
        SELECT id, nome, valor, descricao, data_pagamento, data_criacao
        FROM despesas
        WHERE id = %s
    '''

    with conn.cursor(dictionary=True) as cursor:
        cursor.execute(sql, (id,))
        despesa = cursor.fetchone()

    conn.close()

    if despesa is None:
        return None

    return DespesaOut(**despesa)


def cadastrar(despesa: DespesaIn):
    conn = db.get_db()

    sql = '''
        INSERT INTO despesas (nome, valor, descricao, data_pagamento)
        VALUES (%s, %s, %s, %s)
    '''

    with conn.cursor(dictionary=True) as cursor:
        args = (despesa.nome, despesa.valor, despesa.descricao, despesa.data_pagamento)
        cursor.execute(sql, args)

    conn.commit()
    conn.close()
