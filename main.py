import sqlite3
import customtkinter as ctk

#222831

ctk.set_appearance_mode('Dark')
ctk.set_default_color_theme('blue')

class App:
    def __init__(self, master):
        self.master = master
        self.master.geometry('800x550')
        self.master.title('Agenda barber')

        self.setup_widgets()
        self.tela_agendar()

        self.criar_banco()

    def criar_banco(self):
        conn = sqlite3.connect('Clientes.db')
        cursor = conn.cursor()

        cursor.execute(
"""             CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                hora TEXT NOT NULL,
                nome  TEXT NOT NULL,
                servico TEXT NOT NULL
                ) """
            )
        
        conn.commit()
        conn.close()

    def listar_dados(self):
        conn = sqlite3.connect('Clientes.db')
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM clientes')
        dados = cursor.fetchall()

        conn.commit()
        conn.close()

        return dados
    
    def adicionar_cliente_banco(self,data, hora,nome_cliente, servico):
        conn = sqlite3.connect('Clientes.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO clientes (data,hora,nome,servico) VALUES(?,?,?,?)', (data,hora,nome_cliente, servico))

        conn.commit()
        conn.close()

    def remover_cliente_banco(self,id_cliente):
        conn = sqlite3.connect('Clientes.db')
        cursor = conn.cursor()

        cursor.execute('DELETE FROM clientes WHERE id = ?',(id_cliente,))

        conn.commit()
        conn.close()

        self.atualizar_lista()

    def setup_widgets(self):
        self.box_lay01 = ctk.CTkFrame(self.master, fg_color="#222428")
        self.box_lay01.pack(side='right',fill='both',expand=True)

        self.box_lay02 = ctk.CTkFrame(self.master)
        self.box_lay02.pack(side='left', fill='both')

        ctk.CTkLabel(self.box_lay02, text='Agenda', font=('Arial',20)).pack(pady=(50,0))

        self.btn_tela_agendar = ctk.CTkButton(self.box_lay02, text='Agendar cliente', command=self.tela_agendar)
        self.btn_tela_agendar.pack(padx=10,pady=(20,0))

        self.btn_tela_lista = ctk.CTkButton(self.box_lay02, text='Lista', command=self.tela_lista)
        self.btn_tela_lista.pack(padx=10, pady=10)

    def limpar_tela(self):
        for widget in self.box_lay01.winfo_children():
            widget.destroy()

    def tela_agendar(self):
        self.limpar_tela()

        box_agendar = ctk.CTkFrame(self.box_lay01, fg_color="#2E323A")
        box_agendar.place(relx=0.35, rely=0.3)

        ctk.CTkLabel(box_agendar,text='Agendar', font=('Arial',24)).pack(padx = 10,pady=(20,0))

        box_data = ctk.CTkFrame(box_agendar, fg_color='#2E323A')
        box_data.pack(pady=10)

        ctk.CTkLabel(box_data,text='Data: ', font=('Arial',16)).pack(side='left')

        self.entry_data = ctk.CTkEntry(box_data, width=85)
        self.entry_data.pack(pady=20,side='left')

        ctk.CTkLabel(box_data, text='Hora: ', font=('Arial', 16)).pack(padx = (20,0),side='left')
        self.entry_hora = ctk.CTkEntry(box_data, width=85)
        self.entry_hora.pack(side='left')

        box_dados = ctk.CTkFrame(box_agendar, fg_color='#2E323A')
        box_dados.pack(pady=5)

        label_nome = ctk.CTkLabel(box_dados, text='Nome do cliente: ',font=('Arial',17))
        label_nome.pack(side='left')

        self.entry_nome = ctk.CTkEntry(box_dados)
        self.entry_nome.pack(side='left')

        box_dados_serviços = ctk.CTkFrame(box_agendar, fg_color='#2E323A')
        box_dados_serviços.pack(pady=5)

        ctk.CTkLabel(box_dados_serviços, text='Serviços: ').pack(side='left')
        self.serviços = ctk.CTkComboBox(box_dados_serviços, values=["Fade","Social"])
        self.serviços.pack(side='left')

        botao_agenda = ctk.CTkButton(box_agendar, text='Agendar', command=self.agendar)
        botao_agenda.pack(pady=10)

    def agendar(self):
        data = self.entry_data.get()
        horario = self.entry_hora.get()
        nome = self.entry_nome.get()
        servico = self.serviços.get()

        if (data and horario and nome and servico):
            self.adicionar_cliente_banco(data,horario,nome,servico)
            self.entry_data.delete(0, ctk.END)
            self.entry_hora.delete(0, ctk.END)
            self.entry_nome.delete(0, ctk.END)

    def tela_lista(self):
        self.limpar_tela()

        ctk.CTkLabel(self.box_lay01, text='Lista de clientes agendados', font=('Arial', 24,'bold')).pack(pady=40)
        
        self.box_clientes_layouts = ctk.CTkFrame(self.box_lay01)
        self.box_clientes_layouts.pack(fill='both', padx=(20,20))
        
        self.scroll = ctk.CTkScrollableFrame(self.box_clientes_layouts)
        self.scroll.pack(expand=True, fill='both', padx=(20,20))

        self.atualizar_lista()

    def atualizar_lista(self):

        for widget in self.scroll.winfo_children():
            widget.destroy()

        for cliente in self.listar_dados():
            box_cliente = ctk.CTkFrame(self.scroll)
            box_cliente.pack(pady=5, fill='both')

            ctk.CTkLabel(box_cliente, text=f"{cliente[3]}", font=('Arial',18,'bold')).pack(side='left')            

            botao_remover = ctk.CTkButton(box_cliente, text='X',fg_color='red', width=30, font=('Arial',12,'bold'), command = lambda i=cliente[0]: self.remover_cliente_banco(i))
            botao_remover.pack(side='right',padx=(10))        

            ctk.CTkLabel(box_cliente, text=f"{cliente[1]}", font=('Arial',16,'bold')).pack(side='right')
            ctk.CTkLabel(box_cliente, text=f"{cliente[2]}", font=('Arial',16,)).pack()

if (__name__ == '__main__'):
    root = ctk.CTk()
    app = App(root)
    root.mainloop()