// Minimal headless-Chrome CDP helper (Node 22+, no dependencies).
import { spawn } from "node:child_process";
import fs from "node:fs";
export async function launch(port = 9333, w = 1920, h = 1080) {
  const prof = "/tmp/chalk-cdp-" + port;
  const proc = spawn("google-chrome", ["--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
    "--remote-debugging-port=" + port, "--user-data-dir=" + prof, "--window-size=" + w + "," + h, "about:blank"], { stdio: "ignore" });
  let ws;
  for (let i = 0; i < 50 && !ws; i++) {
    await new Promise(r => setTimeout(r, 200));
    try { const t = await (await fetch("http://127.0.0.1:" + port + "/json")).json(); ws = t.find(x => x.type === "page")?.webSocketDebuggerUrl; } catch {}
  }
  const sock = new WebSocket(ws); await new Promise(r => sock.onopen = r);
  let id = 0; const pend = new Map();
  sock.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
  const send = (method, params = {}) => new Promise((res, rej) => { const i = ++id; pend.set(i, m => m.error ? rej(new Error(method + ": " + m.error.message)) : res(m.result)); sock.send(JSON.stringify({ id: i, method, params })); });
  await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  await send("Page.enable");
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  return {
    send, sleep,
    async goto(url, wait = 2500) { await send("Page.navigate", { url }); await sleep(wait); },
    async ev(expr) { const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true }); return r.result.value; },
    async shot(path, full = false) {
      const p = { format: "png" };
      if (full) { const h2 = await this.ev("document.documentElement.scrollHeight"); p.clip = { x: 0, y: 0, width: w, height: Math.min(h2, 8000), scale: 1 }; p.captureBeyondViewport = true; }
      const r = await send("Page.captureScreenshot", p); fs.writeFileSync(path, Buffer.from(r.data, "base64"));
    },
    close() { try { sock.close(); } catch {} proc.kill(); },
  };
}
