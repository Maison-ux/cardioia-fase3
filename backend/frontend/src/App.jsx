import { useEffect, useState } from "react";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts";

function App() {

  const [dados, setDados] = useState({
    temperatura: 0,
    umidade: 0,
    bpm: 0,
    status: "OFFLINE",
    ia: "SEM ANALISE",
    risco: 0,
    media_bpm: 0,
    pico_bpm: 0,
    tendencia: "SEM DADOS"
  });

  const [historico, setHistorico] = useState([]);

  // =========================================
  // API DADOS
  // =========================================

  async function carregarDados() {

    try {

      const resposta = await fetch(
        "http://127.0.0.1:8000/dados"
      );

      const json = await resposta.json();

      setDados(json);

    } catch (erro) {

      console.log("Erro API:", erro);

    }
  }

  // =========================================
  // HISTÓRICO
  // =========================================

  async function carregarHistorico() {

    try {

      const resposta = await fetch(
        "http://127.0.0.1:8000/historico"
      );

      const json = await resposta.json();

      const ultimos = json.slice(-10);

      setHistorico(ultimos);

    } catch (erro) {

      console.log("Erro histórico:", erro);

    }
  }

  // =========================================
  // LOOP
  // =========================================

  useEffect(() => {

    carregarDados();

    carregarHistorico();

    const intervalo = setInterval(() => {

      carregarDados();

      carregarHistorico();

    }, 1000);

    return () => clearInterval(intervalo);

  }, []);

  // =========================================
  // STATUS COLOR
  // =========================================

  let statusColor = "#3b82f6";

  if (dados.status === "ATENCAO") {
    statusColor = "#facc15";
  }

  if (dados.status === "ALERTA") {
    statusColor = "#ef4444";
  }

  // =========================================
  // IA COLOR
  // =========================================

  let iaColor = "#3b82f6";

  if (dados.ia === "BRADICARDIA") {
    iaColor = "#38bdf8";
  }

  if (dados.ia === "ATENCAO") {
    iaColor = "#facc15";
  }

  if (dados.ia === "RISCO CARDIACO") {
    iaColor = "#ef4444";
  }

  // =========================================
  // RENDER
  // =========================================

  return (

    <div style={styles.container}>

      <h1 style={styles.title}>
        ❤️ CardioIA Dashboard
      </h1>

      {/* STATUS */}

      <div
        style={{
          ...styles.statusBox,
          background: statusColor
        }}
      >
        STATUS: {dados.status}
      </div>

      {/* IA */}

      <div
        style={{
          ...styles.iaBox,
          background: iaColor
        }}
      >
        IA CARDÍACA: {dados.ia}
      </div>

      {/* RISCO */}

      <div style={styles.riskBox}>

        <h2>🧠 RISCO CARDÍACO</h2>

        <h1>{dados.risco}%</h1>

      </div>

      {/* ANALYTICS */}

      <div style={styles.analyticsGrid}>

        <div style={styles.analyticsCard}>
          <h2>📊 MÉDIA BPM</h2>
          <h1>{dados.media_bpm}</h1>
        </div>

        <div style={styles.analyticsCard}>
          <h2>📈 PICO BPM</h2>
          <h1>{dados.pico_bpm}</h1>
        </div>

        <div style={styles.analyticsCard}>
          <h2>🧠 TENDÊNCIA</h2>
          <h1>{dados.tendencia}</h1>
        </div>

      </div>

      {/* CARDS */}

      <div style={styles.grid}>

        <div style={styles.card}>
          <h2>🌡️ Temperatura</h2>
          <p>{dados.temperatura} °C</p>
        </div>

        <div style={styles.card}>
          <h2>💧 Umidade</h2>
          <p>{dados.umidade} %</p>
        </div>

        <div style={styles.card}>
          <h2>❤️ BPM</h2>
          <p>{dados.bpm}</p>
        </div>

        <div style={styles.card}>
          <h2>🚨 Status</h2>
          <p>{dados.status}</p>
        </div>

      </div>

      {/* GRÁFICO */}

      <div style={styles.chartContainer}>

        <h2 style={{ marginBottom: 20 }}>
          Histórico BPM
        </h2>

        <ResponsiveContainer width="100%" height={300}>

          <LineChart data={historico}>

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="id" />

            <YAxis />

            <Tooltip />

            <Line
              type="monotone"
              dataKey="bpm"
              stroke="#ff4d6d"
              strokeWidth={3}
            />

          </LineChart>

        </ResponsiveContainer>

      </div>

      {/* TABELA HISTÓRICO */}

      <div style={styles.tableContainer}>

        <h2 style={{ marginBottom: 20 }}>
          Histórico Completo
        </h2>

        <table style={styles.table}>

          <thead>

            <tr>

              <th>ID</th>

              <th>BPM</th>

              <th>Temp</th>

              <th>Umidade</th>

              <th>Status</th>

              <th>Hora</th>

            </tr>

          </thead>

          <tbody>

            {historico.map((item) => (

              <tr key={item.id}>

                <td>{item.id}</td>

                <td>{item.bpm}</td>

                <td>{item.temperatura}</td>

                <td>{item.umidade}</td>

                <td>{item.status}</td>

                <td>{item.created_at}</td>
                
              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </div>
  );
}

// =========================================
// ESTILOS
// =========================================

const styles = {

  container: {
    minHeight: "100vh",
    background: "#06142b",
    padding: "40px",
    fontFamily: "Arial",
    color: "white",
    textAlign: "center"
  },

  title: {
    fontSize: "48px",
    marginBottom: "30px"
  },

  statusBox: {
    padding: "20px",
    borderRadius: "20px",
    marginBottom: "20px",
    fontSize: "28px",
    fontWeight: "bold"
  },

  iaBox: {
    padding: "20px",
    borderRadius: "20px",
    marginBottom: "20px",
    fontSize: "28px",
    fontWeight: "bold"
  },

  riskBox: {
    background: "#7c3aed",
    padding: "30px",
    borderRadius: "20px",
    marginBottom: "40px"
  },

  analyticsGrid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "20px",
    marginBottom: "40px"
  },

  analyticsCard: {
    background: "#1e293b",
    padding: "25px",
    borderRadius: "20px"
  },

  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "20px",
    marginBottom: "50px"
  },

  card: {
    background: "#12213f",
    padding: "30px",
    borderRadius: "20px",
    boxShadow: "0 0 15px rgba(0,0,0,0.4)"
  },

  chartContainer: {
    background: "#12213f",
    padding: "30px",
    borderRadius: "20px",
    marginBottom: "40px"
  },

  tableContainer: {
    background: "#12213f",
    padding: "30px",
    borderRadius: "20px"
  },

  table: {
    width: "100%",
    borderCollapse: "collapse",
    color: "white"
  }
};

export default App;