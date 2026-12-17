"""Serve this folder at http://127.0.0.1:8765 for local viewing: python serve.py [port]

Any static server works. This one only makes sure .js files go out as JavaScript, which browsers require for
module scripts and which Windows' own file-type table often gets wrong.
"""

import functools
import http.server
import pathlib
import sys


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,  # noqa: RUF012
                      ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json"}


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    handler = functools.partial(Handler, directory=str(pathlib.Path(__file__).parent))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Kyrgyzstan map at http://127.0.0.1:{port}")
        server.serve_forever()


if __name__ == "__main__":
    main()
