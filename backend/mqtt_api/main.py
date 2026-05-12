import ssl
import time

import paho.mqtt.client as mqtt

from mqtt_api.database import engine, SessionLocal, Base
from mqtt_api.models import SensorData

# ============================================
# CRIAR BANCO
# ============================================

Base.metadata.create_all(bind=engine)

# ============================================
# HIVEMQ
# ============================================

BROKER = "5be143cdef1647ada438012f180a9972.s1.eu.hivemq.cloud"

PORT = 8883

USERNAME = "cardioia"

PASSWORD = "Cardio123@"

# ============================================
# DADOS GLOBAIS
# ============================================

dados_esp32 = {
    "temperatura": 0,
    "umidade": 0,
    "bpm": 0,
    "status": "SEM DADOS"
}

# ============================================
# MQTT CONNECT
# ============================================

def on_connect(client, userdata, flags, rc):

    print("Conectado MQTT:", rc)

    client.subscribe("cardioia/temperatura")
    client.subscribe("cardioia/umidade")
    client.subscribe("cardioia/bpm")
    client.subscribe("cardioia/status")

# ============================================
# MQTT MESSAGE
# ============================================

def on_message(client, userdata, msg):

    global dados_esp32

    topico = msg.topic

    payload = msg.payload.decode()

    print(f"Topico: {topico}")
    print(f"Payload: {payload}")

    try:

        if topico == "cardioia/temperatura":
            dados_esp32["temperatura"] = float(payload)

        elif topico == "cardioia/umidade":
            dados_esp32["umidade"] = float(payload)

        elif topico == "cardioia/bpm":
            dados_esp32["bpm"] = int(payload)

        elif topico == "cardioia/status":
            dados_esp32["status"] = payload

        # ====================================
        # SQLITE
        # ====================================

        db = SessionLocal()

        novo_dado = SensorData(
            temperatura=dados_esp32["temperatura"],
            umidade=dados_esp32["umidade"],
            bpm=dados_esp32["bpm"],
            status=dados_esp32["status"]
        )

        db.add(novo_dado)

        db.commit()

        db.close()

        print("Banco atualizado!")

    except Exception as e:

        print("ERRO:", e)

# ============================================
# MQTT CLIENT
# ============================================

mqtt_client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION1
)

mqtt_client.username_pw_set(
    USERNAME,
    PASSWORD
)

mqtt_client.tls_set(
    cert_reqs=ssl.CERT_NONE
)

mqtt_client.tls_insecure_set(True)

mqtt_client.on_connect = on_connect

mqtt_client.on_message = on_message

mqtt_client.connect(BROKER, PORT)

mqtt_client.loop_start()

print("MQTT Worker iniciado...")

# ============================================
# LOOP INFINITO
# ============================================

while True:
    time.sleep(1)