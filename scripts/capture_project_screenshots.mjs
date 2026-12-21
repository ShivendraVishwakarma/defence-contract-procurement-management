import { mkdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const base = process.env.J14_BASE_URL || 'http://127.0.0.1:4200';
const username = process.env.J14_USERNAME;
const password = process.env.J14_PASSWORD;

const targets = await (await fetch('http://127.0.0.1:9222/json/list')).json();
const target = targets.find(x => x.type === 'page' && x.url.startsWith(base));
if (!target) throw new Error('The project frontend tab was not found in the local Edge session.');

const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  ws.addEventListener('open', resolve, { once: true });
  ws.addEventListener('error', reject, { once: true });
});
let id = 0;
const pending = new Map();
ws.addEventListener('message', event => {
  const data = JSON.parse(event.data);
  if (data.id && pending.has(data.id)) {
    const item = pending.get(data.id); pending.delete(data.id);
    if (data.error) item.reject(new Error(data.error.message)); else item.resolve(data.result);
  }
});
function call(method, params = {}) {
  const callId = ++id;
  return new Promise((resolve, reject) => {
    pending.set(callId, { resolve, reject });
    ws.send(JSON.stringify({ id: callId, method, params }));
  });
}
async function evaluate(expression) {
  const result = await call('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.text || 'Browser script failed.');
  return result.result?.value;
}
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
async function waitFor(fn, timeout = 15000) {
  const stop = Date.now() + timeout;
  while (Date.now() < stop) {
    const value = await evaluate(fn);
    if (value) return value;
    await pause(300);
  }
  const state=await evaluate(`({ path: location.pathname, text: document.body.innerText.slice(0,700) })`);
  throw new Error('Timed out waiting for a project screen to load: '+JSON.stringify(state));
}
await call('Page.enable');
await call('Runtime.enable');
await call('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });

const u = JSON.stringify(username), p = JSON.stringify(password);
const current=await evaluate(`({ path: location.pathname, login: !!document.querySelector('#username') })`);
if (current.login) {
  if (!username || !password) throw new Error('Set J14_USERNAME and J14_PASSWORD for the local demo account.');
  const u = JSON.stringify(username), p = JSON.stringify(password);
  await evaluate(`(() => {
    const set = (selector, value) => {
      const el = document.querySelector(selector);
      const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
      setter.call(el, value); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true }));
    };
    set('#username', ${u}); set('#password', ${p}); document.querySelector('form').requestSubmit(); return true;
  })()`);
} else if (current.path !== '/dashboard') {
  await call('Page.navigate', { url: base + '/dashboard' });
}
await waitFor(`location.pathname === '/dashboard' && document.body.innerText.includes('One clear view')`);

const out = join(process.cwd(), 'output', 'screenshots');
await mkdir(out, { recursive: true });
async function capture(name) {
  await pause(1300);
  const shot = await call('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: false });
  await writeFile(join(out, name), Buffer.from(shot.data, 'base64'));
  const summary = await evaluate(`({ path: location.pathname, title: document.title, heading: document.querySelector('h1,h2')?.innerText || '', body: document.body.innerText.slice(0,450) })`);
  process.stdout.write(`${name}: ${JSON.stringify(summary)}\n`);
}
await capture('02-dashboard.png');

await call('Page.navigate', { url: base + '/contracts' });
await waitFor(`!!(location.pathname === '/contracts' && document.querySelectorAll('a[href]').length > 0)`);
await capture('03-contracts.png');
const contractLink = await evaluate(`Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href')).find(h=>/^\\/contracts\\/[^/]+$/.test(h) && !/^\\/contracts\\/new$/.test(h)) || null`);
if (contractLink) {
  await call('Page.navigate', { url: base + contractLink });
  await waitFor(`location.pathname === ${JSON.stringify(contractLink)} && document.body.innerText.length > 250`);
  await capture('04-contract-detail.png');
}
await call('Page.navigate', { url: base + '/contracts/new' });
await waitFor(`!!(location.pathname === '/contracts/new' && document.body.innerText.includes('Create contract'))`);
await capture('05-contract-form.png');

await call('Page.navigate', { url: base + '/procurement' });
await waitFor(`!!(location.pathname === '/procurement' && document.querySelectorAll('a[href]').length > 0)`);
await capture('06-requisitions.png');
const requisitionLink = await evaluate(`Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href')).find(h=>/^\\/procurement\\/[^/]+$/.test(h) && !/^\\/procurement\\/new$/.test(h)) || null`);
if (requisitionLink) {
  await call('Page.navigate', { url: base + requisitionLink });
  await waitFor(`location.pathname === ${JSON.stringify(requisitionLink)} && document.body.innerText.length > 250`);
  await capture('07-requisition-detail.png');
}
await call('Page.navigate', { url: base + '/procurement/new' });
await waitFor(`!!(location.pathname === '/procurement/new' && document.body.innerText.includes('Create requisition'))`);
await capture('08-requisition-form.png');
for (const [name,route] of [['09-vendor-evaluations.png','/vendors'],['10-invoices-and-payments.png','/invoices']]) {
  await call('Page.navigate', { url: base + route });
  await waitFor(`!!(location.pathname === ${JSON.stringify(route)} && document.querySelector('main, h1, h2'))`);
  await capture(name);
}
ws.close();
