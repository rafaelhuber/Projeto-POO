"""
Módulo principal da interface gráfica.
Define a classe App responsável pela janela principal e pelas operações CRUD.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import DateEntry

from gui.form import abrir_formulario
from gui.style import configurar_estilo
from utils.helpers import parse_valor


class App:
    """Classe principal da aplicação de controle de despesas."""

    def __init__(self, root: tk.Tk):
        """Inicializa a janela principal e seus componentes."""
        self.root = root
        self.root.title("Controle de Despesas")
        self.root.geometry("750x450")
        self.root.resizable(False, False)

        configurar_estilo(root)

        # Frame principal
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill="both", expand=True)

        # Botão cadastrar
        btn_add = ttk.Button(main_frame, text="Cadastrar Despesa", command=self.cadastrar_despesa)
        btn_add.pack(pady=5, anchor="w")

        # Configuração do Treeview
        columns = ("Titulo", "Valor", "Situacao", "Data", "Prioridade")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", selectmode="browse")
        self.ordem = {col: True for col in columns}

        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.ordenar(c))

        total_width = 720
        self.tree.column("Titulo", width=int(total_width*0.25), anchor="w")
        self.tree.column("Valor", width=int(total_width*0.15), anchor="center")
        self.tree.column("Situacao", width=int(total_width*0.2), anchor="center")
        self.tree.column("Data", width=int(total_width*0.2), anchor="center")
        self.tree.column("Prioridade", width=int(total_width*0.2), anchor="center")

        self.tree.pack(fill="both", expand=True)

        # Configurações visuais de linhas
        self.tree.tag_configure("evenrow", background="#f9f9f9")
        self.tree.tag_configure("oddrow", background="#ececec")
        self.tree.tag_configure("prio_even", background="#f9f9f9", foreground="red")
        self.tree.tag_configure("prio_odd", background="#ececec", foreground="red")
        self.tree.tag_configure("alert", foreground="red")

        # Frame de ações
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(pady=5, fill="x", anchor="e")
        ttk.Button(action_frame, text="Alterar Selecionada", command=self.alterar_selecionada).pack(side="left", padx=5)
        ttk.Button(action_frame, text="Excluir Selecionada", command=self.excluir_selecionada).pack(side="left", padx=5)

        # Dados de exemplo
        self.adicionar_despesa("Energia Elétrica", "250,00", "Pendente", "15/08/2025", False)
        self.adicionar_despesa("Internet", "120,00", "Paga", "01/08/2025", True)
        self.adicionar_despesa("Água", "90,00", "Pendente", "10/08/2025", False)

    # ---------------- MÉTODOS DE CRUD ----------------

    def cadastrar_despesa(self):
        """Abre o formulário para cadastro de nova despesa."""
        abrir_formulario(self.root, callback=self.adicionar_despesa)

    def adicionar_despesa(self, titulo, valor, situacao, data, prioridade):
        """Adiciona uma nova despesa na tabela."""
        tag = "alert" if prioridade else ("evenrow" if len(self.tree.get_children()) % 2 == 0 else "oddrow")
        prioridade_text = "⚠" if prioridade else ""
        self.tree.insert("", "end", values=(titulo, valor, situacao, data, prioridade_text), tags=(tag,))

    def alterar_selecionada(self):
        """Permite editar uma despesa selecionada."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Selecione uma despesa para alterar.")
            return

        item = self.tree.item(selected)
        prioridade_flag = item['values'][4] == "⚠"

        abrir_formulario(
            self.root,
            titulo=item['values'][0],
            valor=item['values'][1],
            situacao=item['values'][2],
            data=item['values'][3],
            prioridade=prioridade_flag,
            callback=lambda t, v, s, d, p: self.tree.item(
                selected,
                values=(t, v, s, d, "⚠" if p else ""),
                tags=("alert" if p else ("evenrow" if self.tree.index(selected) % 2 == 0 else "oddrow"))
            )
        )

    def excluir_selecionada(self):
        """Remove a despesa selecionada."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Selecione uma despesa para excluir.")
            return
        self.tree.delete(selected)

    # ---------------- ORDENAÇÃO ----------------

    def ordenar(self, chave):
        """Ordena a tabela conforme a coluna clicada."""
        col_index = {"Titulo": 0, "Valor": 1, "Situacao": 2, "Data": 3, "Prioridade": 4}[chave]
        items = [(self.tree.item(i)['values'], i) for i in self.tree.get_children()]

        if chave == "Valor":
            items.sort(key=lambda x: parse_valor(x[0][1]), reverse=not self.ordem[chave])
        elif chave == "Data":
            items.sort(key=lambda x: datetime.strptime(x[0][3], "%d/%m/%Y"), reverse=not self.ordem[chave])
        elif chave == "Prioridade":
            items.sort(key=lambda x: x[0][4], reverse=not self.ordem[chave])
        else:
            items.sort(key=lambda x: x[0][col_index].lower(), reverse=not self.ordem[chave])

        self.ordem[chave] = not self.ordem[chave]

        # Atualiza Treeview
        for i in self.tree.get_children():
            self.tree.delete(i)

        for index, (values, _) in enumerate(items):
            if values[4]:
                tag = "prio_even" if index % 2 == 0 else "prio_odd"
            else:
                tag = "evenrow" if index % 2 == 0 else "oddrow"
            self.tree.insert("", "end", values=values, tags=(tag,))
