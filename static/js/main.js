function renderResult(text, prediction) {
  const pos = prediction.label === "Positive";
  const pct = Math.round(prediction.confidence * 100);
  const words = prediction.words.map(([w, s]) => {
    const a = Math.min(Math.abs(s) / 1.5, 1) * 0.6;
    if (Math.abs(s) < 0.25) return `<span>${w}</span>`;
    const c = s > 0 ? `rgba(16,163,127,${a})` : `rgba(229,72,77,${a})`;
    return `<span class="w" style="background:${c}">${w}</span>`;
  }).join(" ");
  document.getElementById("result").innerHTML = `
    <div class="res ${pos ? "pos" : "neg"}">
      <div class="row"><span class="pill">${prediction.label}</span><span class="conf">${pct}% confidence</span></div>
      <div class="bar"><i style="width:${pct}%"></i></div>
      <div class="hl">${words}</div>
      <div class="legend"><span class="lg pos"></span>pushes positive<span class="lg neg"></span>pushes negative</div>
    </div>`;
  const li = document.createElement("li");
  li.innerHTML = `<span class="dot ${pos ? "pos" : "neg"}"></span><span class="t">${text}</span><span class="p">${pct}%</span>`;
  const hist = document.getElementById("history");
  hist.prepend(li);
}

if (typeof io !== "undefined") {
  $(document).ready(function () {
    const socket = io.connect(location.protocol + "//" + document.domain + ":" + location.port + "/test");
    const input = document.querySelector("#userInput");
    let last = "";
    function send() {
      if (!input.value.trim()) return;
      last = input.value;
      socket.emit("input image", last);
    }
    document.querySelector("#submit").onclick = send;
    input.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); } });
    socket.on("classified", (prediction) => renderResult(last, prediction));
  });
}
