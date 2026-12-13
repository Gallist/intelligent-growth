import http.server,sys
from pathlib import Path
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),Quiet) as httpd:
 Path('qa-port.txt').write_text(str(httpd.server_port))
 httpd.serve_forever()
