import random  
import tkinter as tk  
from tkinter import simpledialog, messagebox  

def escolher_numero():  
    root = tk.Tk()  
    root.withdraw()

    limite = simpledialog.askinteger("Sorteio", "Digite o limite máximo:")  
    if limite:
        numero_sorteado = random.randint(1, limite)  
        messagebox.showinfo("Número Sorteado", f"O número sorteado foi: {numero_sorteado}")  

if __name__ == "__main__":
    escolher_numero()
