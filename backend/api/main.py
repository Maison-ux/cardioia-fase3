from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from mqtt_api.database import SessionLocal
from mqtt_api.models import SensorData

app = FastAPI()

# =========================================
# CORS
# =========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================================
# ROOT
# =========================================

@app.get("/")
def root():

    return {
        "mensagem": "CardioIA API online"
    }

# =========================================
# IA
# =========================================

def analisar_bpm(bpm):

    if bpm < 60:
        return "BRADICARDIA"

    elif bpm <= 100:
        return "NORMAL"

    elif bpm <= 120:
        return "ATENCAO"

    else:
        return "RISCO CARDIACO"

# =========================================
# SCORE
# =========================================

def calcular_risco(bpm):

    if bpm < 60:
        return 40

    elif bpm <= 80:
        return 10

    elif bpm <= 100:
        return 35

    elif bpm <= 120:
        return 70

    return 95

# =========================================
# TENDENCIA
# =========================================

def calcular_tendencia(lista_bpm):

    if len(lista_bpm) < 2:
        return "ESTAVEL"

    if lista_bpm[-1] > lista_bpm[0]:
        return "SUBINDO"

    elif lista_bpm[-1] < lista_bpm[0]:
        return "DESCENDO"

    return "ESTAVEL"

# =========================================
# DADOS
# =========================================

@app.get("/dados")
def dados():

    db = SessionLocal()

    ultimo = db.query(SensorData)\
        .order_by(SensorData.id.desc())\
        .first()

    historico = db.query(SensorData)\
        .order_by(SensorData.id.desc())\
        .limit(10)\
        .all()

    db.close()

    if ultimo:

        lista_bpm = [
            item.bpm for item in historico
        ]

        media_bpm = round(
            sum(lista_bpm) / len(lista_bpm),
            1
        )

        pico_bpm = max(lista_bpm)

        tendencia = calcular_tendencia(
            list(reversed(lista_bpm))
        )

        return {

            "temperatura": ultimo.temperatura,

            "umidade": ultimo.umidade,

            "bpm": ultimo.bpm,

            "status": ultimo.status,

            "ia": analisar_bpm(ultimo.bpm),

            "risco": calcular_risco(ultimo.bpm),

            "media_bpm": media_bpm,

            "pico_bpm": pico_bpm,

            "tendencia": tendencia
        }

    return {

        "temperatura": 0,

        "umidade": 0,

        "bpm": 0,

        "status": "SEM DADOS",

        "ia": "SEM ANALISE",

        "risco": 0,

        "media_bpm": 0,

        "pico_bpm": 0,

        "tendencia": "SEM DADOS"
    }

# =========================================
# HISTORICO
# =========================================

@app.get("/historico")
def historico():

    db = SessionLocal()

    dados = db.query(SensorData)\
        .order_by(SensorData.id.desc())\
        .limit(20)\
        .all()

    resultado = []

    for item in dados:

        resultado.append({

            "id": item.id,

            "temperatura": item.temperatura,

            "umidade": item.umidade,

            "bpm": item.bpm,

            "status": item.status,

            "created_at": item.created_at.strftime(
                "%H:%M:%S"
            )
        })

    db.close()

    return resultado