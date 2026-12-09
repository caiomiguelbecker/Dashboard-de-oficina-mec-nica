# ========================================
# Import bibliotecas necessárias
# ========================================

import customtkinter as ctk
from script_banco import Database
script_banco = Database()
from tkinter import ttk,messagebox

# =======================================
# Puxa os CRUDs do banco de dados
# =======================================

# --- Clientes ---

def listar_clientes():
    clientes = script_banco.listar_clientes()
    return clientes

def buscar_cliente(cliente_id):
    cliente = script_banco.buscar_cliente(cliente_id)
    return cliente

def inserir_cliente(nome, email, telefone):
    script_banco.inserir_cliente(nome, email, telefone)

def atualizar_cliente(cliente_id, nome, email, telefone):
    script_banco.atualizar_cliente(cliente_id, nome, email, telefone)
    
def excluir_cliente(cliente_id):
    script_banco.excluir_cliente(cliente_id)

# --- veiculos ---

def listar_clientes():
    clientes = script_banco.listar_clientes()
    return clientes

def buscar_cliente(cliente_id):
    cliente = script_banco.buscar_cliente(cliente_id)
    return cliente

def inserir_cliente(nome, email, telefone):
    script_banco.inserir_cliente(nome, email, telefone)

# --- servicos ---

# --- peças ---

# --- horarios ---

# --- historico ---

if __name__ == "__main__":
    for cliente in listar_clientes():
        print(cliente)
