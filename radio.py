def localizar(faixas, codigo):
    codigo = codigo.strip().lower()
    pass
    for faixa in faixas:
      if faixa ["codigo"] == codigo:
       return faixa
    
    return None

def minutos_restantes(faixas):
    total = 0
    for faixa in faixas:
        if not  faixa["tocada"]:
            total += faixa["minutos"]

    return total


def registrar(faixas, texto):
    codigo = texto.strip().upper()
    if not codigo:
     return "informe o codigo"

    faixa = localizar(faixas, codigo)
    if faixa is None:
      return "codigo não encontrado"

    if faixa["tocada"]:
       return "faixa já tocada"

    faixa["tocada"] = True
    return "registrada"

 


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#para evitar confusão entre as faixas com titulos iguais 

# 2. Total após o primeiro envio e motivo:
#a função registrar() altera o camp tocada para true

# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# se o radio marcasse a primeira gravação com mesmo titulo poderia registrart uma faixa errada
