from tkinter import *
from tkinter import Tk


class Gui():
    """ Classe da Interface Gráfica
    """
    x_pad = 5
    y_pad = 3
    width_entry = 30
    def __init__(self) -> None:
        self.window = Tk()
        self.window.wm_title("PYSQL versã0 1.0")

        self.txtNome = StringVar()
        self.lblnome = Label(self.window, text="Nome")
        self.entNome = Entry(self.window, textvariable=self.txtNome, width=Gui.width_entry)

        self.listClientes = Listbox(self.window, width=100)
        self.btnViewAll = Button(self.window, text="Ver todos")
        self.lblnome.grid(row=0, column=0)
        self.btnViewAll.grid(row=4, column=0, columnspan=2)

# Para criar uma janela

        window = Tk()
        window.wm_title("PYSQL versão 1.0")

        # Definição das variáveis que recebem os dados inseridos pelo user
        txtNome = StringVar()
        txtSobrenome = StringVar()
        txtEmail = StringVar()
        txtCPF = StringVar()

        # Criando os objetos que farão parte das janelas

        lblnome = Label(window, text="Nome")
        lblsobrenome = Label(window, text="Sobrenome")
        lblemail = Label(window, text="Email")
        lblcpf = Label(window, text="CPF")
        entNome = Entry(window, textvariable=txtNome, width=Gui.width_entry)

        entSobrenome = Entry(window, textvariable=txtSobrenome, width=Gui.width_entry)
        entEmail = Entry(window, textvariable=txtEmail, width=Gui.width_entry)
        entCPF = Entry(window, textvariable=txtCPF, width=Gui.width_entry)
        self.listClientes = Listbox(window, width=100)
        scrollClientes = Scrollbar(window)
        self.btnViewALL = Button(window, text="Ver todos")
        self.btnBuscar = Button(window, text="Buscar")
        self.btnInserir = Button(window, text="Inserir")
        self.btnUpdate = Button(window, text="Atualizar Selecionados")
        self.btnDel = Button(window, text="Deletar Selecionados")
        self.btnClose = Button(window, text="Fechar")
        lblnome.grid(row=0, column=0)
        lblsobrenome.grid(row=1, column=0)
        lblemail.grid(row=2, column=0)
        lblcpf.grid(row=3, column=0)
        entNome.grid(row=0, column=1, padx=50, pady=50)
        entSobrenome.grid(row=1, column=1)
        entEmail.grid(row=2, column=1)
        entCPF.grid(row=3, column=1)
        self.listClientes.grid(row=0, column=2, rowspan=10)
        scrollClientes.grid(row=0, column=6, rowspan=10)
        self.btnViewALL.grid(row=4, column=0, columnspan=2)
        self.btnBuscar.grid(row=5, column=0, columnspan=2)
        self.btnInserir.grid(row=6, column=0, columnspan=2)
        self.btnUpdate.grid(row=7, column=0, columnspan=2)
        self.btnDel.grid(row=8, column=0, columnspan=2)
        self.btnClose.grid(row=9, column=0, columnspan=2)

        # Uniao do Scrollbar com a Listbox

        self.listClientes.configure(yscrollcommand=scrollClientes.set)
        scrollClientes.configure(command=self.listClientes.yview)

        # Adicionar SWAG (aparencia) á interface

        for child in window.winfo_children():
            widget_class = child.__class__.__name__
            if widget_class == "Button":
                child.grid_configure(sticky='WE', padx=Gui.x_pad, pady=Gui.y_pad)
            elif widget_class == "Listbox":
                child.grid_configure(padx=0, pady=0, sticky='NS')
            elif widget_class == "Scrollbar":
                child.grid_configure(padx=0, pady=0, sticky='NS')
            else:
                child.grid_configure(padx=Gui.x_pad, pady=Gui.y_pad, sticky='NS')

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = Gui()
    app.run()
