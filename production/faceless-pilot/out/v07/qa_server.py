from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
s=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
Path('qa-port.txt').write_text(str(s.server_port));s.serve_forever()
