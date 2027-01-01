"""WSGI / Vercel entrypoint for the AWS Student Builder Club at SGBIT platform."""
from club import create_app

app = create_app()
