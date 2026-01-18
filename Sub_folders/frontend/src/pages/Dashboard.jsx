import { useEffect, useState } from "react";
import axios from "axios";
import { socket } from "../services/socket";
import VehicleCard from "../components/VehicleCard";
import AlertPanel from "../components/AlertPanel";
import "../styles/Dashboard.css";

export default function Dashboard() {
  const [connected, setConnected] = useState(false);
  const [vehicles, setVehicles] = useState({});
  const [alerts, setAlerts] = useState([]);
  const [selectedVehicle, setSelectedVehicle] = useState(null);

  // Data Fetching & Socket Logic (Same as your original)
  useEffect(() => {
    axios.get("http://localhost:8000/api/v1/alerts/")
      .then((res) => setAlerts(Array.isArray(res.data) ? res.data : []))
      .catch((err) => console.error("Alert fetch error:", err));
  }, []);

  useEffect(() => {
    socket.onopen = () => {
      setConnected(true);
      socket.send(JSON.stringify({ event: "subscribe", vehicle_id: "all" }));
    };
    socket.onclose = () => setConnected(false);
    socket.onmessage = (e) => {
      try {
        const msg = JSON.parse(e.data);
        if (msg.event === "telemetry_update") {
          setVehicles((prev) => ({
            ...prev,
            [msg.vehicle_id]: { ...prev[msg.vehicle_id], ...msg.data, last_update: msg.timestamp },
          }));
        }
        if (msg.event === "new_alert") {
          setAlerts((prev) => [msg.alert || msg, ...prev]);
        }
      } catch (err) { console.error("WS parse error:", err); }
    };
  }, []);

  return (
    <div className="fleet-monitor-root">
      {/* HEADER SECTION */}
      <header className="top-nav">
        <div className="nav-left">
          <span className="logo-bolt">⚡</span>
          <h1>EV FLEET MONITOR</h1>
        </div>
        <div className={`connection-status ${connected ? 'live' : 'dead'}`}>
          <span className="status-dot"></span>
          {connected ? "CONNECTED" : "DISCONNECTED"}
        </div>
      </header>

      {/* ALERTS SECTION (Full Width) */}
      <section className="alerts-marquee-container">
        <div className="section-label">ALERTS ({alerts.length} active)</div>
        <div className="alerts-list">
          {alerts.map((alert, index) => (
            <div key={index} className={`alert-strip ${alert.severity}`}>
              <span className="alert-id">{alert.vehicle_id || 'EV000'}</span>
              <span className="alert-msg">- {alert.message || alert.event}</span>
            </div>
          ))}
          {alerts.length === 0 && <div className="no-alerts">No active threats detected</div>}
        </div>
      </section>

      {/* ACTIVE VEHICLES SECTION */}
      <section className="fleet-display">
        <div className="section-label">ACTIVE VEHICLES</div>
        <div className="vehicles-scroll-grid">
          {Object.entries(vehicles).map(([id, data]) => (
            <div key={id} onClick={() => setSelectedVehicle({id, ...data})} className="card-click-wrapper">
              <VehicleCard id={id} data={data} />
            </div>
          ))}
        </div>
      </section>

      {/* CHARTS / ANALYTICS SECTION (The Bottom Box) */}
      <section className="analytics-box">
        <div className="section-label">
          SELECTED VEHICLE: <span className="highlight">{selectedVehicle ? selectedVehicle.id : "Select a vehicle to view metrics"}</span>
        </div>
        
        <div className="charts-container">
          <div className="chart-placeholder">
            <p>[ Speed Chart - Last 5 Minutes ]</p>
            {/* Yahan Chart.js ya Recharts laga lena baad mein */}
            <div className="dummy-graph speed"></div>
          </div>
          <div className="chart-placeholder">
            <p>[ Battery Voltage Chart - Last 5 Minutes ]</p>
            <div className="dummy-graph voltage"></div>
          </div>
        </div>
      </section>
    </div>
  );
}