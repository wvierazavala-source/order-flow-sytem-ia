const eq = document.getElementById('equity');
const ctx = eq.getContext('2d');
const points = [15, 24, 19, 31, 36, 34, 44, 51, 56, 62, 67, 72];

ctx.strokeStyle = '#1e90ff';
ctx.lineWidth = 2;
ctx.beginPath();
points.forEach((p, i) => {
  const x = i * 24 + 8;
  const y = 110 - p;
  if (i === 0) ctx.moveTo(x, y);
  else ctx.lineTo(x, y);
});
ctx.stroke();

setInterval(() => {
  const pnl = document.getElementById('pnlDay');
  const base = 2450;
  const jitter = Math.floor((Math.random() - 0.5) * 400);
  const value = base + jitter;
  pnl.textContent = `${value >= 0 ? '+' : ''}$${value.toLocaleString()}`;
  pnl.className = value >= 0 ? 'pos' : 'neg';
}, 2000);
