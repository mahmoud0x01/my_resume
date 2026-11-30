import http from 'node:http';
import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { extname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('./dist/', import.meta.url));
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.xml': 'application/xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.gif': 'image/gif', '.pdf': 'application/pdf', '.woff2': 'font/woff2', '.txt': 'text/plain; charset=utf-8' };
const port = Number(process.env.PORT || 4190);
const base = new URL(process.env.PORTFOLIO_BASE_URL || 'https://mahmoudouf.com/').pathname.replace(/\/?$/, '/');

http.createServer(async (req, res) => {
  res.setHeader('X-Robots-Tag', 'noindex');
  try {
    const url = new URL(req.url, 'http://localhost');
    if (!url.pathname.startsWith(base)) {
      if (url.pathname === '/') { res.writeHead(302, { Location: base }).end(); return; }
      throw new Error('Outside base path');
    }
    let path = resolve(root, decodeURIComponent(url.pathname.slice(base.length)));
    if (!path.startsWith(root) && `${path}${sep}` !== root) throw new Error('Outside preview');
    let file = await stat(path);
    if (file.isDirectory()) {
      if (!url.pathname.endsWith('/')) {
        res.writeHead(308, { Location: `${url.pathname}/${url.search}` }).end();
        return;
      }
      path = join(path, 'index.html');
      file = await stat(path);
    }
    if (!file.isFile()) throw new Error('Missing file');
    res.writeHead(200, { 'Content-Type': types[extname(path)] || 'application/octet-stream', 'Content-Length': file.size });
    if (req.method === 'HEAD') res.end();
    else createReadStream(path).pipe(res);
  } catch {
    res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
    const fallback = createReadStream(join(root, '404.html'));
    fallback.on('error', () => res.end('Build the prototype before starting the preview.'));
    fallback.pipe(res);
  }
}).listen(port, '127.0.0.1', () => console.log(`Portfolio preview http://localhost:${port}${base}`));
