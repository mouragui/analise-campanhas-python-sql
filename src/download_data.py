"""Baixa somente o CSV necessário da fonte oficial. Não extrai caminhos do ZIP."""
import io
import zipfile
import urllib.request
from pathlib import Path

URL='https://archive.ics.uci.edu/static/public/222/bank%2Bmarketing.zip'
root=Path(__file__).resolve().parents[1]
with urllib.request.urlopen(URL,timeout=60) as response:
    archive=zipfile.ZipFile(io.BytesIO(response.read()))
nested=zipfile.ZipFile(io.BytesIO(archive.read('bank.zip')))
target=root/'data'/'bank-full.csv'
target.parent.mkdir(exist_ok=True)
target.write_bytes(nested.read('bank-full.csv'))
print('Base salva em',target)
