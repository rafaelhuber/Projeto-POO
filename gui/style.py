"""
Define estilos visuais para a aplicação Tkinter.
"""

from tkinter import ttk


def configurar_estilo(root):
    """Aplica um tema moderno e estiliza elementos do Tkinter."""
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("Treeview", rowheight=25, font=("Segoe UI", 10))
    style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
    style.configure("TButton", font=("Segoe UI", 11), padding=6)
    style.configure("TLabel", font=("Segoe UI", 10))
    style.map("Treeview", background=[("selected", "#3399FF")], foreground=[("selected", "white")])
