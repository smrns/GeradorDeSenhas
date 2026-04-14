import tkinter as tk
from tkinter import messagebox
import random
import string

class GeradorSenhas:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Senhas - SM")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        # Variável para armazenar o comprimento
        self.comprimento = tk.IntVar(value=12)

        # Título
        titulo = tk.Label(root, text="Gerador de Senhas", font=("Arial", 16, "bold"))
        titulo.pack(pady=10)

        # Frame para o comprimento
        frame_comprimento = tk.Frame(root)
        frame_comprimento.pack(pady=5)

        lbl_comprimento = tk.Label(frame_comprimento, text="Quantidade de caracteres:", font=("Arial", 10))
        lbl_comprimento.pack(side=tk.LEFT, padx=5)

        spin_comprimento = tk.Spinbox(frame_comprimento, from_=4, to=50, textvariable=self.comprimento, width=5, font=("Arial", 10))
        spin_comprimento.pack(side=tk.LEFT, padx=5)

        # Botão gerar
        btn_gerar = tk.Button(root, text="Gerar Senha", command=self.gerar_senha, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), padx=10)
        btn_gerar.pack(pady=10)

        # Campo de exibição da senha
        self.senha_var = tk.StringVar()
        entrada_senha = tk.Entry(root, textvariable=self.senha_var, font=("Arial", 12), justify="center", state="readonly", width=30)
        entrada_senha.pack(pady=5)

        # Botão copiar
        btn_copiar = tk.Button(root, text="Copiar para área de transferência", command=self.copiar_senha, bg="#2196F3", fg="white", font=("Arial", 9))
        btn_copiar.pack(pady=5)

        # Label informativa
        info = tk.Label(root, text="A senha conterá letras maiúsculas, minúsculas, números e símbolos.", font=("Arial", 8), fg="gray")
        info.pack(pady=5)

    def gerar_senha(self):
        try:
            comp = self.comprimento.get()
            if comp < 4:
                messagebox.showwarning("Aviso", "O comprimento mínimo é 4. Usando 4.")
                comp = 4
                self.comprimento.set(4)

            # Definir os caracteres possíveis
            caracteres = string.ascii_letters + string.digits + string.punctuation

            # Gerar senha aleatória
            senha = ''.join(random.choice(caracteres) for _ in range(comp))

            self.senha_var.set(senha)
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

    def copiar_senha(self):
        senha = self.senha_var.get()
        if senha:
            self.root.clipboard_clear()
            self.root.clipboard_append(senha)
            self.root.update()  # Mantém o conteúdo na área de transferência
            messagebox.showinfo("Copiado", "Senha copiada para a área de transferência!")
        else:
            messagebox.showwarning("Aviso", "Nenhuma senha para copiar. Gere uma senha primeiro.")

if __name__ == "__main__":
    root = tk.Tk()
    app = GeradorSenhas(root)
    root.mainloop()