"""
Módulo responsável pelo formulário de cadastro e edição de despesas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime


def abrir_formulario(root, titulo="", valor="", situacao="", data="", prioridade=False, callback=None):
    """
    Cria e exibe o formulário de despesa.

    :param root: janela principal (Tk)
    :param titulo: texto inicial do campo título
    :param valor: valor inicial
    :param situacao: situação inicial ("Pendente" ou "Paga")
    :param data: data inicial no formato dd/mm/yyyy
    :param prioridade: booleano indicando prioridade
    :param callback: função a ser chamada ao salvar os dados
    """
    form = tk.Toplevel(root)
    form.title("Cadastro de Despesa")
    form.geometry("360x240")
    form.resizable(False, False)
    form.grab_set()

    ttk.Label(form, text="Título:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_titulo = ttk.Entry(form, width=30)
    entry_titulo.grid(row=0, column=1, padx=5, pady=5)
    entry_titulo.insert(0, titulo)

    ttk.Label(form, text="Valor:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_valor = ttk.Entry(form, width=30)
    entry_valor.grid(row=1, column=1, padx=5, pady=5)
    entry_valor.insert(0, valor)

    ttk.Label(form, text="Situação:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_situacao = ttk.Combobox(form, width=28, state="readonly", values=("Pendente", "Paga"))
    entry_situacao.grid(row=2, column=1, padx=5, pady=5)
    entry_situacao.set(situacao if situacao else "Pendente")

    ttk.Label(form, text="Data:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry_data = DateEntry(form, width=27, background='darkblue', foreground='white', date_pattern='dd/mm/yyyy')
    entry_data.grid(row=3, column=1, padx=5, pady=5)
    entry_data.set_date(data if data else datetime.today())

    prioridade_var = tk.BooleanVar(value=prioridade)
    chk_prioridade = ttk.Checkbutton(form, text="Prioridade", variable=prioridade_var)
    chk_prioridade.grid(row=4, column=1, padx=5, pady=5, sticky="w")

    def salvar():
        t = entry_titulo.get().strip()
        v = entry_valor.get().strip()
        s = entry_situacao.get().strip()
        d = entry_data.get().strip()
        p = prioridade_var.get()

        if not t or not v or not s or not d:
            messagebox.showwarning("Atenção", "Preencha todos os campos.")
            return
        try:
            datetime.strptime(d, "%d/%m/%Y")
        except ValueError:
            messagebox.showwarning("Atenção", "Data inválida. Use dd/mm/aaaa.")
            return

        if callback:
            callback(t, v, s, d, p)
        form.destroy()

    ttk.Button(form, text="Salvar", command=salvar).grid(row=5, column=0, padx=5, pady=15)
    ttk.Button(form, text="Cancelar", command=form.destroy).grid(row=5, column=1, padx=5, pady=15)
