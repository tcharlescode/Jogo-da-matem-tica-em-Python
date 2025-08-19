import tkinter as tk
from tkinter import messagebox
import random
from datetime import datetime

# Variáveis globais
pontuacao = 0
nivel = 1
resposta_correta = 0
historico = []
inicio_tempo = None
nome_jogador = ""

# Função para gerar nova pergunta
def nova_pergunta():
    global resposta_correta, nivel
    feedback_label.config(text="")  # Limpa feedback

    # Ajusta dificuldade
    limite = 10 + (nivel - 1) * 5
    num1 = random.randint(1, limite)
    num2 = random.randint(1, limite)
    operacao = random.choice(["+", "-", "*", "/"])
    
    if operacao == "+":
        resposta_correta = num1 + num2
    elif operacao == "-":
        if num1 < num2:
            num1, num2 = num2, num1
        resposta_correta = num1 - num2
    elif operacao == "*":
        resposta_correta = num1 * num2
    else:  # divisão
        resposta_correta = num1
        num1 = num1 * num2

    pergunta_label.config(text=f"Quanto é {num1} {operacao} {num2}?")
    entrada_resposta.delete(0, tk.END)
    pontuacao_label.config(text=f"Pontuação: {pontuacao}  |  Nível: {nivel}")

# Função para verificar resposta
def verificar_resposta(event=None):
    global pontuacao, nivel, inicio_tempo
    try:
        resposta = float(entrada_resposta.get())
        if abs(resposta - resposta_correta) < 0.001:  # tolerância
            pontuacao += 10
            feedback_label.config(text="✅ Muito bem!", fg="green")
        else:
            feedback_label.config(text=f"❌ Resposta certa: {resposta_correta}", fg="red")
        
        nivel = pontuacao // 50 + 1
        pontuacao_label.config(text=f"Pontuação: {pontuacao}  |  Nível: {nivel}")

        # Verifica se atingiu 100 pontos
        if pontuacao >= 100:
            tempo_final = datetime.now()
            tempo_decorrido = tempo_final - inicio_tempo
            historico.append(f"{nome_jogador} - {datetime.now().strftime('%d/%m/%Y %H:%M:%S')} - Pontos: {pontuacao} - Tempo: {tempo_decorrido}")
            
            resposta = messagebox.askyesno("Parabéns!", f"🎉 Parabéns {nome_jogador}!\nVocê concluiu o jogo em {tempo_decorrido}.\nQuer continuar jogando?")
            if resposta:
                resetar_jogo()
            else:
                janela.destroy()
        else:
            janela.after(1500, nova_pergunta)
    except ValueError:
        feedback_label.config(text="Digite um número!", fg="orange")

# Função para resetar jogo após vitória
def resetar_jogo():
    global pontuacao, nivel, inicio_tempo
    pontuacao = 0
    nivel = 1
    inicio_tempo = datetime.now()
    nova_pergunta()

# Função para mostrar histórico
def mostrar_historico():
    historico_texto = "\n".join(historico) if historico else "Nenhuma pontuação ainda."
    messagebox.showinfo("Histórico de Pontos", historico_texto)

# Função para perguntar nome antes de iniciar
def solicitar_nome():
    def salvar_nome():
        global nome_jogador, inicio_tempo
        nome_jogador = nome_entry.get().strip()
        if nome_jogador:
            nome_janela.destroy()
            iniciar_jogo()
        else:
            messagebox.showwarning("Atenção", "Digite seu nome para continuar.")

    nome_janela = tk.Tk()
    nome_janela.title("Digite seu nome")
    nome_janela.geometry("300x150")

    tk.Label(nome_janela, text="Qual é o seu nome?", font=("Arial", 12)).pack(pady=10)
    nome_entry = tk.Entry(nome_janela, font=("Arial", 12))
    nome_entry.pack(pady=5)
    nome_entry.focus()

    tk.Button(nome_janela, text="Iniciar", command=salvar_nome).pack(pady=10)
    nome_janela.mainloop()

# Função principal do jogo
def iniciar_jogo():
    global janela, pergunta_label, entrada_resposta, feedback_label, pontuacao_label, inicio_tempo

    janela = tk.Tk()
    janela.title("Jogo Educativo de Matemática")
    janela.geometry("600x350")

    # Widgets
    pergunta_label = tk.Label(janela, text="", font=("Arial", 16))
    pergunta_label.pack(pady=20)

    entrada_resposta = tk.Entry(janela, font=("Arial", 14))
    entrada_resposta.pack()
    entrada_resposta.focus()

    botao_verificar = tk.Button(janela, text="Verificar", command=verificar_resposta)
    botao_verificar.pack(pady=10)

    feedback_label = tk.Label(janela, text="", font=("Arial", 14))
    feedback_label.pack(pady=5)

    pontuacao_label = tk.Label(janela, text=f"Pontuação: {pontuacao}  |  Nível: {nivel}", font=("Arial", 14))
    pontuacao_label.pack(pady=5)

    # Botão de histórico no canto inferior direito
    botao_historico = tk.Button(janela, text="📜 Histórico", command=mostrar_historico)
    botao_historico.place(relx=0.95, rely=0.95, anchor="se")  # canto inferior direito

    # Enter como verificar
    janela.bind('<Return>', verificar_resposta)

    # Inicia cronômetro
    inicio_tempo = datetime.now()
    nova_pergunta()
    janela.mainloop()

# Começa solicitando o nome
solicitar_nome()
