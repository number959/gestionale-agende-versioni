# -*- coding: utf-8 -*-
"""Scrive i caratteri dei PDF in dati/caratteri/ (dalla 1.13, la pianificazione mensile delle sale operatorie).

Sono gli stessi delle pagine, quelli del sito della clinica: Inter per il testo e Manrope per i titoli
(static/fonts, licenza OFL, le licenze si copiano accanto). Nelle pagine sono WOFF2 «variabili» (tutti i pesi in un
file) e divisi in due metà, le lettere latine e quelle latine in più (latin, latin-ext), come li dà Google Fonts. Il PDF
(reportlab) vuole invece un file TrueType per ogni peso: qui si fissa il peso (Inter 400 e 700, Manrope 700), si uniscono
le due metà e si tolgono le tabelle che reportlab non usa (legature, crenatura, varianti). Le lettere restano quelle
disegnate dagli autori.

Si lancia solo se cambiano i caratteri di static/fonts; servono fontTools e brotli, che al programma non servono:

    pip install fonttools brotli
    python strumenti/genera_caratteri_pdf.py

e poi le prove (prove_report_sale.py apre i tre file con reportlab e controlla le lettere italiane)."""
import os
import shutil
import sys
import tempfile

from fontTools.merge import Merger
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(QUI, 'static', 'fonts')
USCITA = os.path.join(QUI, 'dati', 'caratteri')
# (file da scrivere, famiglia, nome del peso, peso, i due WOFF2 di partenza)
CARATTERI = (
    ('Inter-Regular.ttf', 'Inter', 'Regular', 400, ('inter-latin.woff2', 'inter-latin-ext.woff2')),
    ('Inter-Bold.ttf', 'Inter', 'Bold', 700, ('inter-latin.woff2', 'inter-latin-ext.woff2')),
    ('Manrope-Bold.ttf', 'Manrope', 'Bold', 700, ('manrope-latin.woff2', 'manrope-latin-ext.woff2')),
)
LICENZE = ('OFL-Inter.txt', 'OFL-Manrope.txt')
# le tabelle che reportlab non legge: tolte prima di unire le due metà (la crenatura e le legature unite male
# farebbero solo danni, e il file resta piccolo)
SUPERFLUE = ('GSUB', 'GPOS', 'GDEF', 'STAT', 'MVAR', 'HVAR', 'VVAR', 'avar', 'fvar', 'gvar', 'cvar', 'DSIG')


def statico(percorso, peso, uscita):
    f = TTFont(percorso)
    f = instancer.instantiateVariableFont(f, {'wght': peso})
    for t in SUPERFLUE:
        if t in f:
            del f[t]
    f.flavor = None
    f.save(uscita)


def nomi(f, famiglia, stile):
    tabella = f['name']
    completo = '%s %s' % (famiglia, stile)
    for numero, valore in ((1, famiglia), (2, stile), (3, '%s-%s;dati/caratteri' % (famiglia, stile)), (4, completo),
                           (6, '%s-%s' % (famiglia, stile)), (16, famiglia), (17, stile)):
        tabella.setName(valore, numero, 3, 1, 0x409)
    tabella.names = [n for n in tabella.names if n.nameID <= 6 or n.nameID in (13, 14, 16, 17) or n.nameID == 0]
    grassetto = stile == 'Bold'
    f['head'].macStyle = 1 if grassetto else 0
    f['OS/2'].fsSelection = (f['OS/2'].fsSelection & ~0b1100001) | (0b100000 if grassetto else 0b1000000)
    f['OS/2'].usWeightClass = 700 if grassetto else 400


def main():
    os.makedirs(USCITA, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='caratteri-pdf-')
    try:
        for nome, famiglia, stile, peso, parti in CARATTERI:
            pezzi = []
            for k, parte in enumerate(parti):
                p = os.path.join(tmp, '%s-%d.ttf' % (nome, k))
                statico(os.path.join(FONTS, parte), peso, p)
                pezzi.append(p)
            unito = Merger().merge(pezzi)
            nomi(unito, famiglia, stile)
            destinazione = os.path.join(USCITA, nome)
            unito.save(destinazione)
            prova = TTFont(destinazione)
            lettere = prova.getBestCmap()
            mancano = [c for c in 'àèéìòùÀÈÉÌÒÙ«»·—–€ łŁřš' if ord(c) not in lettere]
            if mancano:
                sys.exit('%s: mancano %r' % (nome, mancano))
            print('%-18s %6d byte, %d lettere' % (nome, os.path.getsize(destinazione), len(lettere)))
        for licenza in LICENZE:
            shutil.copy2(os.path.join(FONTS, licenza), os.path.join(USCITA, licenza))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
