# FIAP - Faculdade de Informática e Administração Paulista

# Relatório Comparativo — IR Além 2

## ❤️ CardioIA - Inteligência Artificial em Séries Temporais de Saúde

---

## 👥 Integrantes

* Maison Wendrel Bezerra Ramos – RM: 565616
* Italo Domingues – RM: 561787

---

## 👨‍🏫 Professores

### Tutor(a)

* Caique Nonato da Silva Bezerra

### Coordenador(a)

* André Godoi Chiovato

---

# 📌 Objetivo

O objetivo do IR Além 2 foi aplicar conceitos de Inteligência Artificial em séries temporais de saúde utilizando sinais vitais simulados de frequência cardíaca (BPM).

O projeto buscou desenvolver uma lógica inteligente capaz de:

* Classificar batimentos cardíacos
* Detectar possíveis riscos cardíacos
* Identificar tendências temporais
* Gerar métricas analíticas em tempo real

---

# 🧠 Arquitetura Desenvolvida

O sistema CardioIA foi dividido em múltiplas camadas:

* ESP32 simulado no Wokwi
* Comunicação MQTT utilizando HiveMQ Cloud
* Backend Python com FastAPI
* Persistência SQLite
* Dashboard React
* Camada de IA temporal

Os dados simulados foram transmitidos em tempo real através do protocolo MQTT e armazenados no banco SQLite para posterior análise temporal.

---

# 📊 Lógica de Inteligência Artificial

A camada de IA implementada utiliza regras heurísticas para classificação cardíaca.

Os batimentos cardíacos foram divididos em categorias:

| BPM | Classificação |
|---|---|
| Menor que 60 | Bradicardia |
| 60 até 100 | Normal |
| 101 até 120 | Atenção |
| Acima de 120 | Risco Cardíaco |

Além disso, o sistema calcula:

* Score de risco
* Média BPM
* Pico BPM
* Tendência temporal

---

# 📈 Análise Temporal

A análise temporal foi realizada utilizando o histórico armazenado no banco SQLite.

O sistema compara os últimos valores de BPM para identificar:

* Tendência de subida
* Tendência de descida
* Estabilidade cardíaca

Essa abordagem simula sistemas reais utilizados em monitoramento hospitalar e telemedicina.

---

# ⚙️ Tecnologias Utilizadas

* Python
* FastAPI
* SQLite
* React
* MQTT
* HiveMQ Cloud
* ESP32
* Wokwi
* Pandas

---

# 🔍 Comparação de Métodos

Durante o desenvolvimento, foram comparadas duas abordagens:

## Método Tradicional

Uso de regras condicionais simples:

* Fácil implementação
* Alta velocidade
* Baixo custo computacional

## Método Inteligente Temporal

Uso de análise temporal e métricas cardíacas:

* Melhor interpretação dos dados
* Identificação de tendências
* Maior aproximação de sistemas reais

---

# 📌 Resultados Obtidos

O sistema conseguiu:

* Monitorar sinais cardíacos em tempo real
* Persistir informações em banco
* Exibir dashboard analítico
* Classificar riscos automaticamente
* Identificar tendências cardíacas

Os resultados demonstraram a viabilidade da integração entre IoT, Cloud Computing e Inteligência Artificial aplicada à saúde digital.

---

# 🚀 Conclusão

O projeto CardioIA demonstrou como tecnologias modernas podem ser utilizadas para construir sistemas inteligentes de monitoramento médico.

A integração entre IoT, APIs REST, MQTT e Inteligência Artificial permitiu a criação de uma plataforma funcional, escalável e próxima de soluções reais utilizadas em saúde digital.

Além do aprendizado técnico, o projeto contribuiu para o desenvolvimento de habilidades relacionadas a arquitetura Full Stack, análise temporal e integração de sistemas distribuídos.

---

# 📄 Referências

* Documentação FastAPI
* Documentação React
* HiveMQ Cloud
* Wokwi ESP32 Simulator
* SQLite Documentation
* Pandas Documentation