"""
Ponto de entrada do sistema de Controle de Despesas.
Inicializa a interface gráfica e executa o aplicativo.
"""

import tkinter as tk
from gui.app import App


def main():
    """Inicializa e executa o aplicativo principal."""
    root = tk.Tk()
    app = App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
