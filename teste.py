from dados import salvar_habito, carregar_habitos, registrar_atividade, carregar_registros
from datetime import datetime


data_hoje = datetime.today().strftime("%Y-%m-%d")
registrar_atividade("Tomar vitamina D", data_hoje, True)

print("Registros: ")
print(carregar_registros())