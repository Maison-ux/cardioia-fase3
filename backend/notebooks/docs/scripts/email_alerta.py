# =========================================
# SIMULADOR DE ALERTA CARDIACO
# =========================================

def enviar_email(destinatario, assunto, mensagem):

    print("===================================")
    print("SIMULACAO DE ENVIO DE E-MAIL")
    print("===================================")

    print(f"Para: {destinatario}")
    print(f"Assunto: {assunto}")

    print("Mensagem:")
    print(mensagem)

    print("===================================")
    print("E-mail enviado com sucesso!")
    print("===================================")


# =========================================
# TESTE
# =========================================

bpm = 135

if bpm > 120:

    enviar_email(

        destinatario="medico@cardioia.com",

        assunto="ALERTA CARDIACO",

        mensagem=f"""
Paciente apresentou BPM elevado.

BPM Atual: {bpm}

Status:
RISCO CARDIACO

Acao recomendada:
Encaminhamento medico imediato.
"""
    )