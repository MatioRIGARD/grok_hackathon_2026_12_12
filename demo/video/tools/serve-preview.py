# /// script
# requires-python = ">=3.11"
# dependencies = ["starlette==1.7.0", "uvicorn==0.53.0"]
# ///
"""Serve the player with HTTP Range support for seeking original MP4 footage."""
from pathlib import Path
import uvicorn
from starlette.applications import Starlette
from starlette.routing import Mount
from starlette.staticfiles import StaticFiles

app = Starlette(routes=[Mount('/', StaticFiles(directory=Path(__file__).resolve().parents[1] / 'public', html=True))])
if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8794)
