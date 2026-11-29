import tkinter as tk

janela = tk.Tk()
janela.geometry("300x200")
janela.title("Gerenciador de tarefas")

def login_back():
    cadastro.destroy()
    janela.deiconify()

def cad_user():
    janela.withdraw()
    cadastro = tk.Toplevel(janela)
    cadastro.title("Cadastro")
    cadastro.geometry("400x300")
    tk.Label(cadastro, text="Cadastro de usuário").pack()
    tk.Button(cadastro, text="voltar",command=cad_user).pack()


tk.Label(janela, text="Login/Cadastro").pack()

tk.Label(janela, text="Nome de Usuário").pack()
user_name = tk.Entry(janela)
user_name.pack()
tk.Label(janela, text="Senha").pack()
user_password = tk.Entry(janela)
user_password.pack()

tk.Button(janela, text="Entrar").pack()


tk.Label(janela, text="Não possui cadastro?").pack()   
tk.Button(janela, text="Cadastrar-se", command=cad_user).pack()


janela.mainloop()