const metrics = {
  sessions: 12,
  containment: 0.67,
  escalation: 0.33,
  p95_ms: 180
};

const list = document.getElementById("metrics");
document.getElementById("summary").textContent = "Metricas do laboratorio, sem modelo real.";
for (const [key, value] of Object.entries(metrics)) {
  const item = document.createElement("li");
  item.textContent = key + ": " + value;
  list.appendChild(item);
}
