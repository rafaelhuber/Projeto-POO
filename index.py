""" import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import DateEntry

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Controle de Despesas")
        self.root.geometry("750x450")
        self.root.resizable(False, False)

        # ----------------- ESTILO -----------------
        style = ttk.Style(root)
        style.theme_use("clam")  # Tema moderno
        style.configure("Treeview", rowheight=25, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
        style.configure("TButton", font=("Segoe UI", 11), padding=6)
        style.configure("TLabel", font=("Segoe UI", 10))
        # Seleção azul
        style.map("Treeview", background=[("selected", "#3399FF")], foreground=[("selected", "white")])

        # ----------------- FRAME PRINCIPAL -----------------
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill="both", expand=True)

        # Botão cadastrar
        btn_add = ttk.Button(main_frame, text="Cadastrar Despesa", command=self.cadastrar_despesa)
        btn_add.pack(pady=5, anchor="w")

        # ----------------- TREEVIEW -----------------
        columns = ("Titulo", "Valor", "Situacao", "Data", "Prioridade")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", selectmode="browse")

        # Configurar cabeçalhos e link de ordenação
        self.ordem = {col: True for col in columns}  # controle de ordem crescente/decrescente
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.ordenar(c))

        # Ajustar larguras proporcionais
        total_width = 720
        self.tree.column("Titulo", width=int(total_width*0.25), anchor="w")
        self.tree.column("Valor", width=int(total_width*0.15), anchor="center")
        self.tree.column("Situacao", width=int(total_width*0.2), anchor="center")
        self.tree.column("Data", width=int(total_width*0.2), anchor="center")
        self.tree.column("Prioridade", width=int(total_width*0.2), anchor="center")

        self.tree.pack(fill="both", expand=True)
        # ------------------ Configurar cores das tags ------------------
        self.tree.tag_configure("evenrow", background="#f9f9f9")
        self.tree.tag_configure("oddrow", background="#ececec")
        self.tree.tag_configure("prio_even", background="#f9f9f9", foreground="red")
        self.tree.tag_configure("prio_odd", background="#ececec", foreground="red")

        # Linhas alternadas e alerta vermelho
        self.tree.tag_configure("evenrow", background="#f9f9f9")
        self.tree.tag_configure("oddrow", background="#ececec")
        self.tree.tag_configure("alert", foreground="red")

        # ----------------- BOTÕES ALTERAR / EXCLUIR -----------------
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(pady=5, fill="x", anchor="e")
        self.btn_alterar = ttk.Button(action_frame, text="Alterar Selecionada", command=self.alterar_selecionada)
        self.btn_alterar.pack(side="left", padx=5)
        self.btn_excluir = ttk.Button(action_frame, text="Excluir Selecionada", command=self.excluir_selecionada)
        self.btn_excluir.pack(side="left", padx=5)

        # ----------------- DADOS INICIAIS -----------------
        self.adicionar_despesa("Energia Elétrica", "250,00", "Pendente", "15/08/2025", False)
        self.adicionar_despesa("Internet", "120,00", "Paga", "01/08/2025", True)
        self.adicionar_despesa("Água", "90,00", "Pendente", "10/08/2025", False)
    # ----------------- FORMULÁRIO -----------------
    def abrir_formulario(self, titulo="", valor="", situacao="", data="", prioridade=False, callback=None):
        form = tk.Toplevel(self.root)
        form.title("Cadastro de Despesa")
        form.geometry("360x240")
        form.resizable(False, False)
        form.grab_set()

        # Título
        ttk.Label(form, text="Título:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        entry_titulo = ttk.Entry(form, width=30)
        entry_titulo.grid(row=0, column=1, padx=5, pady=5)
        entry_titulo.insert(0, titulo)

        # Valor
        ttk.Label(form, text="Valor:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        entry_valor = ttk.Entry(form, width=30)
        entry_valor.grid(row=1, column=1, padx=5, pady=5)
        entry_valor.insert(0, valor)

        # Situação
        ttk.Label(form, text="Situação:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        entry_situacao = ttk.Combobox(form, width=28, state="readonly")
        entry_situacao['values'] = ("Pendente", "Paga")
        entry_situacao.grid(row=2, column=1, padx=5, pady=5)
        entry_situacao.set(situacao if situacao else "Pendente")

        # Data
        ttk.Label(form, text="Data:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        entry_data = DateEntry(form, width=27, background='darkblue', foreground='white', date_pattern='dd/mm/yyyy')
        entry_data.grid(row=3, column=1, padx=5, pady=5)
        entry_data.set_date(data if data else datetime.today())

        # Prioridade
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

    # ----------------- CADASTRO -----------------
    def cadastrar_despesa(self):
        self.abrir_formulario(callback=lambda t, v, s, d, p: self.adicionar_despesa(t, v, s, d, p))

    def adicionar_despesa(self, titulo, valor, situacao, data, prioridade):
        tag = "alert" if prioridade else ("evenrow" if len(self.tree.get_children()) % 2 == 0 else "oddrow")
        prioridade_text = "⚠" if prioridade else ""
        self.tree.insert("", "end", values=(titulo, valor, situacao, data, prioridade_text), tags=(tag,))

    # ----------------- ALTERAR / EXCLUIR -----------------
    def alterar_selecionada(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Selecione uma despesa para alterar.")
            return
        item = self.tree.item(selected)
        prioridade_flag = item['values'][4] == "⚠"
        self.abrir_formulario(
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
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Selecione uma despesa para excluir.")
            return
        self.tree.delete(selected)

    # ----------------- ORDENAÇÃO -----------------
    def ordenar(self, chave):
        col_index = {"Titulo": 0, "Valor": 1, "Situacao": 2, "Data": 3, "Prioridade": 4}[chave]
        items = [(self.tree.item(i)['values'], i) for i in self.tree.get_children()]

        if chave == "Valor":
            items.sort(key=lambda x: float(x[0][1].replace(",", ".").replace("R$", "")), reverse=not self.ordem[chave])
        elif chave == "Data":
            items.sort(key=lambda x: datetime.strptime(x[0][3], "%d/%m/%Y"), reverse=not self.ordem[chave])
        elif chave == "Prioridade":
            items.sort(key=lambda x: x[0][4], reverse=not self.ordem[chave])  # True > False
        else:
            items.sort(key=lambda x: x[0][col_index].lower(), reverse=not self.ordem[chave])

        self.ordem[chave] = not self.ordem[chave]

        # Remove todos os itens e reinsere na ordem correta
        for i in self.tree.get_children():
            self.tree.delete(i)

        for index, (values, _) in enumerate(items):
            if values[4]:  # Coluna Prioridade marcada
                tag = "prio_even" if index % 2 == 0 else "prio_odd"
            else:
                tag = "evenrow" if index % 2 == 0 else "oddrow"

            self.tree.insert("", "end", values=values, tags=(tag,))



if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
 """