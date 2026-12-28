# -*- coding: utf-8 -*-
"""Prepara la pagina del cruscotto online da mettere su internet (GitHub Pages): in una cartella nuova o vuota copia i
file che il programma mostra in /cruscotto-online/, con le licenze dei caratteri e delle icone e un README. Non si
collega a niente: i file li carica a mano chi pubblica. Si lancia dentro gestionale/:

    python strumenti/pagina_cruscotto.py CARTELLA"""
import os
import shutil
import sys

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, QUI)
from cruscotto_online import _CARATTERI, _FILE_PAGINA  # noqa: E402

FILE = {nome: 'cruscotto_online/' + nome for nome in ('index.html',) + _FILE_PAGINA}
FILE.update({'fonts/' + nome: 'fonts/' + nome for nome in _CARATTERI + ('OFL-Inter.txt', 'OFL-Manrope.txt')})
FILE['LICENZE.txt'] = 'icone/LICENZE.txt'
README = '# Cruscotto\n\nLa pagina del cruscotto. I numeri sono chiusi a chiave.\n'


def prepara(cartella):
    if os.path.isdir(cartella) and os.listdir(cartella):
        raise SystemExit('La cartella %s non è vuota: scegline una nuova.' % cartella)
    os.makedirs(os.path.join(cartella, 'fonts'))
    for nome, da in FILE.items():
        shutil.copyfile(os.path.join(QUI, 'static', da), os.path.join(cartella, nome))
    with open(os.path.join(cartella, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(README)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    prepara(sys.argv[1])
    print('Pagina pronta in %s' % os.path.abspath(sys.argv[1]))
