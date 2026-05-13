# FIAP - Faculdade de Informática e Administração Paulista

# ❤️ CardioIA - Monitoramento Cardíaco Inteligente com IoT e IA

## 👥 Nome do grupo

CardioIA Team

## 🧑‍💻 Integrantes:

* Maison Wendrel Bezerra Ramos – RM: 565616
* Italo Domingues – RM: 561787

## 👨‍🏫 Professores:

### Tutor(a)

* Caique Nonato da Silva Bezerra

### Coordenador(a)

* André Godoi Chiovato

---

# 📌 Descrição

O projeto CardioIA tem como objetivo desenvolver uma plataforma inteligente de monitoramento cardíaco em tempo real utilizando conceitos de Internet das Coisas (IoT), computação em nuvem, APIs REST, banco de dados e Inteligência Artificial.

A solução simula um sistema moderno de monitoramento médico utilizando ESP32 no ambiente Wokwi, comunicação MQTT via HiveMQ Cloud e processamento backend em Python.

O sistema realiza:

* Captura de sinais simulados
* Comunicação em tempo real
* Persistência de dados
* Dashboard interativo
* Histórico temporal
* Analytics cardíaco
* Classificação inteligente de risco

O projeto foi dividido em três grandes etapas:

---

# 🚀 Projeto Principal

Implementação da arquitetura IoT utilizando:

* ESP32
* Wokwi
* MQTT
* HiveMQ Cloud
* Dashboard React
* Banco SQLite

---

# 🧠 IR Além 1

Desenvolvimento de uma API REST inteligente utilizando FastAPI para:

* Processamento dos dados cardíacos
* Histórico temporal
* Integração Full Stack
* Analytics médicos
* Classificação de risco cardíaco

---

# 📊 IR Além 2

Implementação da camada de Inteligência Artificial e análise temporal:

* Score de risco cardíaco
* Tendência BPM
* Pico cardíaco
* Média BPM
* Histórico inteligente
* Dashboard analítico

---

⚠️ Este projeto é uma simulação educacional e não substitui avaliação médica profissional.

---

# 📁 Estrutura de pastas

* `frontend`: dashboard React
* `mqtt_api`: worker MQTT
* `api`: API REST FastAPI
* `docs`: documentação
* `notebooks`: estudos IA
* `prints`: imagens do sistema
* `videos`: vídeos demonstrativos
* `README.md`: documentação principal

---

# ⚙️ Como executar o sistema

## 📌 Pré-requisitos

* Python 3.x
* Node.js
* VS Code
* Conta HiveMQ Cloud

---

# 📥 Instalação das dependências

## Backend

```bash
pip install fastapi uvicorn sqlalchemy paho-mqtt
```

---

## Frontend

```bash
cd frontend

npm install
```

---

# ▶️ Execução do sistema

## 1. Executar MQTT Worker

```bash
python -m mqtt_api.main
```

---

## 2. Executar API FastAPI

```bash
uvicorn api.main:app --reload
```

---

## 3. Executar Frontend React

```bash
cd frontend

npm run dev -- --host
```

---

# 🧠 Tecnologias utilizadas

## Backend

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Paho MQTT

---

## Frontend

* React
* Vite
* Recharts

---

## Cloud

* HiveMQ Cloud
* MQTT

---

## IoT

* ESP32
* Wokwi

---

# 📊 Funcionalidades

## ✅ IoT
* Sensores simulados
* BPM dinâmico
* Temperatura
* Umidade

---

## ✅ Comunicação
* MQTT Publish/Subscribe
* Comunicação em tempo real
* Integração Cloud

---

## ✅ Backend
* API REST
* Histórico SQLite
* Persistência de dados
* Analytics cardíaco

---

## ✅ Dashboard
* Atualização realtime
* Histórico visual
* Tabela temporal
* Gráfico BPM
* Analytics médicos

---

## ✅ Inteligência Artificial
* Classificação BPM
* Score de risco cardíaco
* Tendência temporal
* Detecção de risco

---

# 🏗️ Arquitetura do Sistema

```txt
ESP32 (Wokwi)
        ↓
HiveMQ Cloud (MQTT)
        ↓
MQTT Worker Python
        ↓
SQLite
        ↓
FastAPI
        ↓
React Dashboard
```

---

# 📈 Analytics Implementados

O sistema realiza:

* Média BPM
* Pico BPM
* Tendência cardíaca
* Histórico temporal
* Score de risco

---

# 🚨 Classificação Inteligente

| BPM | Classificação |
|---|---|
| < 60 | Bradicardia |
| 60 - 100 | Normal |
| 101 - 120 | Atenção |
| > 120 | Risco Cardíaco |

---

# 🎥 Demonstração

📌 https://youtu.be/dehNPfRyB_U?si=EE1-qoXq6D2WcVQt

👉 EM DESENVOLVIMENTO

---

# 🚀 Histórico de versões

* 0.1.0 - Estrutura inicial IoT
* 0.2.0 - Integração MQTT
* 0.3.0 - Backend FastAPI
* 0.4.0 - Dashboard React
* 0.5.0 - Persistência SQLite
* 0.6.0 - Analytics cardíaco
* 0.7.0 - IA de risco
* 0.8.0 - Histórico temporal
* 0.9.0 - Arquitetura Full Stack
* 1.0.0 - Sistema final integrado

---

# 📄 Licença

Projeto acadêmico desenvolvido para a FIAP.
