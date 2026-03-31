from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

class MeuHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        html = f"""
        <html>
            <body>
                <h1>Nome do Aluno: João Pedro Skalski</h1>
                <h2>Data e Hora: {agora}</h2>
            </body>
        </html>
        """
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

server = HTTPServer(("0.0.0.0", 80), MeuHandler)
server.serve_forever()
