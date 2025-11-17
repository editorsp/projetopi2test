import streamlit as st
import pandas as pd
import funcoes

st.title("Cadastro de clientes")
nome = st.text_input("Digite o nome: ")
telefone = st.text_input("Digite o telefone: ")
endereco = st.text_input("Digite o endereço: ")

if st.button("Adicionar cliente"):
    funcoes.insereDados(nome, telefone, endereco)
    st.success("Cliente adicionado")

if st.button("Listar clientes"):
    dados = funcoes.listarDados()
    tb = pd.DataFrame(dados, columns=["ID", "Nome", "Telefone", "Endereço"])
    st.header("Lista de clientes")
    st.table(tb)