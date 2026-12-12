import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen


address = ("127.0.0.1", 8765)
editor = f"http://{address[0]}:{address[1]}/profiledata.html?from=dowod"

try:
    server = ThreadingHTTPServer(address, SimpleHTTPRequestHandler)
except OSError:
    with urlopen(editor, timeout=3) as response:
        if response.read() != Path("profiledata.html").read_bytes():
            raise SystemExit("Port 8765 jest zajety przez inna aplikacje.")
    webbrowser.open(editor)
else:
    with server:
        print(editor)
        webbrowser.open(editor)
        server.serve_forever()
