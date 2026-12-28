# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""他·Him 观察窗本地静态服务（http://127.0.0.1:11437）。
只托管一个 HTML；数据来自桥接 11436 的 him 端点（CORS 已放行）。
用法：py him_view_server.py
"""
import http.server, socketserver, os

ROOT = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(ROOT, "him-observatory.html")
PORT = 11437

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html") or "Him" in self.path or self.path.endswith(".html"):
            try:
                data = open(HTML, "rb").read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except Exception as e:
                self.send_response(500); self.end_headers(); self.wfile.write(str(e).encode())
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, *a): pass

if __name__ == "__main__":
    with socketserver.TCPServer(("127.0.0.1", PORT), H) as srv:
        print(f"[him-view] 观察窗: http://127.0.0.1:{PORT}/  (数据来自桥接 11436)")
        srv.serve_forever()
