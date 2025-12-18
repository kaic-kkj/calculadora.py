from tkinter import *
from tkinter import ttk

cor1 = '#201e21'  # preto
cor2 = "#f5f5f5"  # branco
cor3 = "#7f6599"  # roxo
cor4 = "#8C8392"  # cinza
janela = Tk()
janela.title('calculadora')
janela.geometry('470x636')

janela.config(bg=cor1)
# frames

frameTela = Frame(janela, width=470, height=200, bg=cor2)
frameTela.grid(row=0, column=0)

frameCorpo = Frame(janela, width=470, height=436, bg=cor1)
frameCorpo.grid(row=1, column=0)

todos_valores = ''
# CRANDO FUNCAO

def entrada_valores(event):
    global todos_valores
    
    todos_valores = todos_valores + str(event)
   
    #passando valor pra tela
    valor_texto.set(todos_valores)

# FUNCAO CALCULAR

def calcular():
    global todos_valores
    resultado = eval(todos_valores)
    
    valor_texto.set(str(resultado))
    
# FUNCAO LIMPAR TELA

def limpar():
    global todos_valores
    todos_valores = ""
    valor_texto.set("")

# CRIANDO VISOR DE TELA
valor_texto = StringVar()

p_label = Label(frameTela, textvariable=valor_texto, width=17, height=6, padx=7, relief=FLAT, anchor='e', justify=RIGHT, font=('Ivy 35'), bg=cor2, fg=cor1)
p_label.place(x=0, y=0)

# PRIMEIRA LINHA

b_C = Button(frameCorpo, command= limpar, text='C', width=24, height=4, bg=cor4,
             fg=cor1, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_C.place(x=0, y=0)

b_porc = Button(frameCorpo, command = lambda: entrada_valores('%'), text='%', width=12, height=4, bg=cor3,
                fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_porc.place(x=236, y=0)

b_barra = Button(frameCorpo, command = lambda: entrada_valores('/'),text='/', width=12, height=4, bg=cor3,
                 fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_barra.place(x=364, y=0)

# SEGUNDA LINHA

b_7 = Button(frameCorpo, command = lambda: entrada_valores('7'),text='7', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_7.place(x=0, y=87)

b_8 = Button(frameCorpo, command = lambda: entrada_valores('8'),text='8', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_8.place(x=116, y=87)

b_9 = Button(frameCorpo, command = lambda: entrada_valores('9'),text='9', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_9.place(x=236, y=87)

b_vezes = Button(frameCorpo, command = lambda: entrada_valores('*'),text='x', width=12, height=4, bg=cor3,
                 fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_vezes.place(x=364, y=87)

# TERCEIRA LINHA

b_4 = Button(frameCorpo, command = lambda: entrada_valores('4'),text='4', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_4.place(x=0, y=174)

b_5 = Button(frameCorpo, command = lambda: entrada_valores('5'),text='5', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_5.place(x=116, y=174)

b_6 = Button(frameCorpo, command = lambda: entrada_valores('6'),text='6', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_6.place(x=236, y=174)

b_menos = Button(frameCorpo, command = lambda: entrada_valores('-'),text='-', width=12, height=4, bg=cor3,
                 fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_menos.place(x=364, y=174)

# QUARTA LINHA

b_1 = Button(frameCorpo, command = lambda: entrada_valores('1'),text='1', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_1.place(x=0, y=261)

b_2 = Button(frameCorpo, command = lambda: entrada_valores('2'),text='2', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_2.place(x=116, y=261)

b_3 = Button(frameCorpo, command = lambda: entrada_valores('3'),text='3', width=12, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_3.place(x=236, y=261)

b_mais = Button(frameCorpo, command = lambda: entrada_valores('+'),text='+', width=12, height=4, bg=cor3,
                fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_mais.place(x=364, y=261)

# QUINTA LINHA

b_0 = Button(frameCorpo, command = lambda: entrada_valores('0'),text='0', width=24, height=4, bg=cor1,
             fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_0.place(x=0, y=348)

b_ponto = Button(frameCorpo, command = lambda: entrada_valores(','),text=',', width=12, height=4, bg=cor1,
                 fg=cor2, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_ponto.place(x=236, y=348)

b_igual = Button(frameCorpo, command = calcular,text='=', width=12, height=4, bg=cor3,
                 fg=cor1, font=('Ivy 13 bold '), relief=RAISED, overrelief=RIDGE)
b_igual.place(x=364, y=348)





janela.mainloop()
