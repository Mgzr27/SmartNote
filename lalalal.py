import tkinter as tk
from datetime import datetime

# =========================
# CLASSE TAREFA
# =========================

class Tarefa:

    def __init__(self, nome, horario):
        self.nome = nome
        self.horario = horario
        self.concluida = False

    def concluir(self):
        self.concluida = True


# =========================
# GERENCIADOR DE TAREFAS
# =========================

class GerenciadorTarefas:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, nome, horario):
        tarefa = Tarefa(nome, horario)
        self.tarefas.append(tarefa)

    def concluir_tarefa(self, indice):
        if 0 <= indice < len(self.tarefas):
            self.tarefas[indice].concluir()

    def verificar_atrasos(self):
        agora = datetime.now().strftime("%H:%M")
        atrasadas = []

        for tarefa in self.tarefas:
            if tarefa.horario <= agora and not tarefa.concluida:
                atrasadas.append(tarefa.nome)

        return atrasadas


# =========================
# INTERFACE DO SISTEMA
# =========================

class InterfaceTaskBook:

    def __init__(self, root):

        self.gerenciador = GerenciadorTarefas()

        root.title("TaskBook")
        root.geometry("450x500")

        titulo = tk.Label(root, text="TASKBOOK", font=("Arial", 20))
        titulo.pack(pady=10)

        self.entrada_nome = tk.Entry(root)
        self.entrada_nome.pack(pady=5)
        self.entrada_nome.insert(0, "Nome da tarefa")

        self.entrada_hora = tk.Entry(root)
        self.entrada_hora.pack(pady=5)
        self.entrada_hora.insert(0, "Horario (HH:MM)")

        botao_add = tk.Button(root, text="Adicionar tarefa", command=self.adicionar)
        botao_add.pack(pady=5)

        botao_concluir = tk.Button(root, text="Concluir tarefa", command=self.concluir)
        botao_concluir.pack(pady=5)

        self.lista = tk.Listbox(root)
        self.lista.pack(fill="both", expand=True, pady=10)

        self.alerta = tk.Label(root, text="", fg="red")
        self.alerta.pack()

        botao_verificar = tk.Button(root, text="Verificar tarefas", command=self.verificar)
        botao_verificar.pack(pady=5)

    def adicionar(self):

        nome = self.entrada_nome.get()
        horario = self.entrada_hora.get()

        self.gerenciador.adicionar_tarefa(nome, horario)

        self.atualizar_lista()

    def concluir(self):

        selecionado = self.lista.curselection()

        if selecionado:
            indice = selecionado[0]
            self.gerenciador.concluir_tarefa(indice)

        self.atualizar_lista()

    def atualizar_lista(self):

        self.lista.delete(0, tk.END)

        for tarefa in self.gerenciador.tarefas:

            status = "✔" if tarefa.concluida else "⏳"

            texto = f"{tarefa.nome} - {tarefa.horario} {status}"

            self.lista.insert(tk.END, texto)

    def verificar(self):

        atrasadas = self.gerenciador.verificar_atrasos()

        if atrasadas:
            self.alerta.config(text="⚠ Tarefa atrasada: " + ", ".join(atrasadas))
        else:
            self.alerta.config(text="Todas tarefas em dia")


# =========================
# EXECUÇÃO
# =========================

if __name__ == "__main__":

    root = tk.Tk()

    app = InterfaceTaskBook(root)

    root.mainloop()