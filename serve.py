"""Starts the website and API: python serve.py [port]"""
import os, sys

from waitress import serve

from club import create_app

if __name__ == "__main__":
    port = int(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PORT", "8080"))
    host = os.environ.get("HOST", "127.0.0.1")
    print(f"AWS Student Builder Club at SGBIT: http://{host}:{port}/", flush=True)
    serve(create_app(), host=host, port=port, threads=12, max_request_body_size=50 * 1024 * 1024)
