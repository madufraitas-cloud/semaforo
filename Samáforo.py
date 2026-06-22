# para perguntar: Na aula do código Morse, usamos pontos e traços para transmitir mensagens. O semáforo também transmite mensagens? O quê?

# aguarde resposta como:
# Verde = pode passar
# Amarelo = atenção
# Vermelho = pare

# explica:

# O semáforo é uma forma de comunicação visual. Ele usa luzes, tempo e sequência para controlar o trânsito. Hoje vamos simular essa lógica usando Python.
import time

print("🟢 VERDE - carros podem passar")
time.sleep(3)

print("🟡 AMARELO - atenção")
time.sleep(1)

print("🔴 VERMELHO - pare")
time.sleep(3)
import time
time.sleep(3)
import time

while True:
    print("🟢 VERDE - carros podem passar")
    time.sleep(3)

    print("🟡 AMARELO - atenção")
    time.sleep(1)

    print("🔴 VERMELHO - pare")
    time.sleep(3)

    print("--------------------------")
    while True:Enquanto for verdadeiro, repita para sempre.
        import time

while True:
    print("🟢 VERDE - carros podem passar")
    time.sleep(5)

    print("🟡 AMARELO - atenção")
    time.sleep(2)

    print("🔴 VERMELHO - pare")
    time.sleep(4)

    print("--------------------------")
    import time

def mostrar_sinal(cor, mensagem, tempo):
    print(f"{cor} {mensagem}")
    time.sleep(tempo)

while True:
    mostrar_sinal("🟢", "VERDE - carros podem passar", 3)
    mostrar_sinal("🟡", "AMARELO - atenção", 1)
    mostrar_sinal("🔴", "VERMELHO - pare", 3)
    print("--------------------------")
    def mostrar_sinal(cor, mensagem, tempo)
        import time

while True:
    print("🟢 VERDE - carros podem passar")

    resposta = input("Algum pedestre apertou o botão? (s/n): ")

    if resposta == "s":
        print("Pedido recebido. Aguarde...")

        time.sleep(1)

        print("🟡 AMARELO - atenção")
        time.sleep(2)

        print("🔴 VERMELHO - carros parados")
        print("🚶 Pedestre pode atravessar")
        time.sleep(5)

        print("Voltando ao fluxo normal...")

    else:
        print("Nenhum pedestre aguardando. Mantendo fluxo dos carros.")

    print("--------------------------")
    import time

for numero in range(5, 0, -1):
    print(f"🚶 Pedestre pode atravessar: {numero}")
    time.sleep(1)
    