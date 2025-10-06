import json
import os
from datetime import datetime

CAMINHO_ARQUIVO = "habitos.json"

DIAS_SEMANA = ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo", "diario"]

def validar_habito(habito: dict) -> bool:
    if not habito.get("nome"):
        print("Error: nome vazio")
        return False
    if habito.get("tipo") not in ["remedio", "rotina", "outro"]:
        print("Error: Tipo inválido")
        return False
    try:
        datetime.strptime(habito.get("horario",""), "%H:%M")
    except ValueError:
        print("Error: Horário inválido")
        return False
    if not all(dia in DIAS_SEMANA for dia in habito.get("frequencia", [])):
        print("Error: Frequencia inválida")
        return False
    return True


def carregar_habitos():
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_habito(habito: dict):
    habitos = carregar_habitos()
    habitos.append(habito)
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(habitos, f, indent=4, ensure_ascii=False)

CAMINHO_REGISTROS = "registros.json"

def carregar_registros():
    if not os.path.exists(CAMINHO_REGISTROS):
        return[]
    
    with open(CAMINHO_REGISTROS, "r", encoding="utf-8") as f:   
        return json.load(f)

def registrar_atividade(habito_nome: str, data: str, feito:bool):
    registros = carregar_registros()
    novo_registro = {
            "data": data,
            "nome": habito_nome,
            "feito": feito 
        }

    registros.append(novo_registro)
    with open(CAMINHO_REGISTROS, "w", encoding="utf-8") as f: 
        json.dump(registros, f, indent=4, ensure_ascii=False)