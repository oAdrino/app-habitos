import streamlit as st
from dados import validar_habito, salvar_habito, carregar_habitos, registrar_atividade, carregar_registros
from datetime import datetime

st.title("GERENCIADOR DE HÁBITOS!")

nome = st.text_input("Adicione o nome do hábito ou remédio: ")
tipo = st.selectbox("tipo", ["remédio", "rotina", "outro"])
horario = st.time_input("Horário")
frequencia = st.multiselect("Frequência", ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo", "diario"])
observacoes = st.text_area("Obervações (opcional)")

if st.button("Salvar"):
    
    print("Botão clicado!")
    
    habito = {
        "nome": nome,
        "tipo": tipo,
        "horario": horario.strftime("%H:%M"),
        "frequencia": frequencia,
        "observacoes": observacoes
    }

    print("Hábito montado:", habito)
    
    if frequencia == ["diario"]:
        habito["frequencia"] = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
        
    if validar_habito(habito):
        print("Validado!")
        salvar_habito(habito)
        st.success("Hábito salvo com sucesso!")
    else:
        print('habito inválido!')
        st.error("Erro: verifique os dados preenchidos.")
        
st.subheader("Hábitos cadastrados")

habitos = carregar_habitos()

for h in habitos:
    with st.expander(h["nome"]):
        st.write(f"Tipo: {h['tipo']}"),
        st.write(f"Horário: {h['horario']}"),
        st.write(f"Frequência: {', '.join(h['frequencia'])}"),
        st.write(f"Observações: {h.get('observacoes', 'Nenhuma')}")

st.subheader("Registrar hábitos de hoje")

data_hoje = datetime.today().strftime("%Y-%m-%d")
habitos = carregar_habitos()

for h in habitos:
    feito = st.checkbox(f"{h['nome']} ({h['horario']})", key=f"{h['nome']}_{h['horario']}")
    if st.button(f"Registrar {h['nome']}", key=f"btn_{h['nome']}_{h['horario']}"):
        registrar_atividade(h["nome"], data_hoje, feito)
        st.success(f"Registro salvo para {h['nome']} em {data_hoje}")