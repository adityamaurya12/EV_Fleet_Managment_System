export default function VehicleCard({ id, data }) {
  const status =
    data.soc < 10
      ? "critical"
      : data.soc < 20 || data.motor_temp > 80
      ? "warning"
      : "ok";

  return (
    <div className={`vehicle-card ${status}`}>
      <h3>{id}</h3>

      <div className="vc-row">
        <span>Speed</span>
        <b>{data.speed} km/h</b>
      </div>

      <div className="vc-row">
        <span>Battery</span>
        <b>{data.soc}%</b>
      </div>

      <div className="vc-row">
        <span>Voltage</span>
        <b>{data.battery_voltage} V</b>
      </div>

      <div className="vc-row">
        <span>Motor Temp</span>
        <b>{data.motor_temp} °C</b>
      </div>

      <small>
        Last update:{" "}
        {data.last_update
          ? new Date(data.last_update).toLocaleTimeString()
          : "-"}
      </small>
    </div>
  );
}
