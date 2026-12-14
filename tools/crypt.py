#!/usr/bin/env python3
"""Cifra/decifra la pagina gm (AES-GCM, chiave PBKDF2-SHA256 600000 iterazioni), stesso schema di sopravvivenza_farmaci.
  cifra:   python3 tools/crypt.py enc SORGENTE.html index.html   (password da variabile GM_PW)
  decifra: python3 tools/crypt.py dec index.html SORGENTE.html   (password da variabile GM_PW)
Il sorgente in chiaro NON va mai nella repo."""
import os, sys, re, base64, hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
IT = 600000
HERE = os.path.dirname(os.path.abspath(__file__))

def key(pw, salt): return hashlib.pbkdf2_hmac('sha256', pw.encode(), salt, IT, 32)

def enc(src, dst, pw):
    # stesso SALT della versione pubblicata: il "Ricordami" sull'iPhone resta valido dopo ogni aggiornamento.
    # L'IV invece è sempre nuovo (obbligatorio con AES-GCM).
    salt = None
    if os.path.exists(dst):
        m = re.search(r"SALT='([^']*)'", open(dst, encoding='utf-8').read())
        if m: salt = base64.b64decode(m.group(1))
    salt, iv = salt or os.urandom(16), os.urandom(12)
    ct = AESGCM(key(pw, salt)).encrypt(iv, open(src, 'rb').read(), None)
    tpl = open(os.path.join(HERE, 'wrapper.html'), encoding='utf-8').read()
    b = lambda x: base64.b64encode(x).decode()
    out = tpl.replace('@@SALT@@', b(salt)).replace('@@IV@@', b(iv)).replace('@@CT@@', b(ct))
    open(dst, 'w', encoding='utf-8').write(out)

def dec(src, dst, pw):
    s = open(src, encoding='utf-8').read()
    g = lambda n: base64.b64decode(re.search(n + r"='([^']*)'", s).group(1))
    pt = AESGCM(key(pw, g('SALT'))).decrypt(g('IV'), g('CT'), None)
    open(dst, 'wb').write(pt)

if __name__ == '__main__':
    pw = os.environ.get('GM_PW')
    if not pw: sys.exit('Imposta la password nella variabile GM_PW')
    {'enc': enc, 'dec': dec}[sys.argv[1]](sys.argv[2], sys.argv[3], pw)
