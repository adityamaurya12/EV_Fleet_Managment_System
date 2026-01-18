import axios from "axios";

export default function AlertPanel({ alerts, setAlerts }) {
  const acknowledge = async (id) => {
    try {
      await axios.post(`http://localhost:8000/api/v1/alerts/${id}/acknowledge`);
      setAlerts((prev) => prev.filter((a) => a.alert_id !== id));
    } catch (e) {
      console.error("Ack failed", e);
    }
  };

  return (
    <div className="alerts-panel">
      <h2>ALERTS ({alerts.length})</h2>
      {alerts.map((a) => (
        <div key={a.alert_id} className={`alert ${a.severity.toLowerCase()}`}>
          <b>{a.vehicle_id}</b> — {a.message}
          <button onClick={() => acknowledge(a.alert_id)}>Acknowledge</button>
        </div>
      ))}
    </div>
  );
}
