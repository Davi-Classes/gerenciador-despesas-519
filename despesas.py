import db


def listar():
    conn = db.get_db()
    
    sql = '''
        SELECT id, nome, valor, descricao, data_pagamento, data_criacao
        FROM despesas
    '''

    with conn.cursor(dictionary=True) as cursor:
        cursor.execute(sql)
        dados = cursor.fetchall()

    conn.close()
    return dados
