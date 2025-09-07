import tkinter as tk 
from tkinter import messagebox

class Cadastro:
    def __init__ (self):
        self.janela = tk.Tk()
        self.janela.title ("Ferramenta de Cadastro")
        
        self.nome_label = tk.Label (self.janela, text = "Nome:")
        self.nome_label.grid (row=0, column=0, padx=5,pady=5)
        self.nome_entry = tk.Entry (self.janela, width=30)
        self.nome_entry.grid (row=0, column=1, padx=5, pady=5)
        
        self.email_label = tk.Label (self.janela, text = "Email:")
        self.email_label.grid (row=1, column=0, padx=5,pady=5)
        self.email_entry = tk.Entry (self.janela, width=30)
        self.email_entry.grid (row=1, column=1, padx=5, pady=5)
        
        self.telefone_label = tk.Label (self.janela, text = "Telefone:")
        self.telefone_label.grid (row=2, column=0, padx=5,pady=5)
        self.telefone_entry = tk.Entry (self.janela, width=30)
        self.telefone_entry.grid (row=2, column=1, padx=5, pady=5)
        
        self.cadastrar_button = tk.Button (self.janela, text = "Cadastrar", command = self.cadastrar)
        self.cadastrar_button.grid (row=3, column=0, columnspan=2, padx=5,pady=5)
        
        self.listar_button = tk.Button (self.janela, text = "Listar Cadastros", command = self.listar_cadastros)
        self.listar_button.grid (row=4, column=0,columnspan=2, padx=5, pady=5)
        
        self.lista_text = tk.Text (self.janela, width=40, height=10)
        self.lista_text.grid (row=5, column=0, columnspan=2, padx=5, pady=5)
        
        self.cadastros = []
        
    def cadastrar(self):
        nome = self.nome_entry.get()
        email = self.email_entry.get()
        telefone = self.telefone_entry.get()
        
        if nome and email and telefone:
            self.cadastros.append ({"nome": nome, "email": email, "telefone": telefone})
            messagebox.showinfo ("Cadastro", "Cadastro realizado com sucesso!")
            self.nome_entry.delete (0, tk.END)
            self.email_entry.delete (0, tk.END)
            self.telefone_entry.delete (0, tk.END)
        else:
            messagebox.showerror ("Erro", "Preencha todos os campos!")
    
    def listar_cadastros (self):
        self.lista_text.delete ("1.0", tk.END)
        for i, cadastro in enumerate (self.cadastros):
                self.lista_text.insert (tk.END, f"Cadastro {i+1}:\nNome: {cadastro['nome']}\nEmail: {cadastro['email']}\nTelefone {cadastro['telefone']}\n\n")
    
    def run (self):
        self.janela.mainloop()
        
if __name__ == "__main__":
    cadastro = Cadastro()
    cadastro.run()