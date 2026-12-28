# -*- mode: python ; coding: utf-8 -*-
"""Ricetta PyInstaller. Un solo file, niente finestra nera, icona della clinica.

Si usa cosi, sul PC dove deve girare:
    pyinstaller --clean --noconfirm gestionale.spec
Il risultato e' dist/Gestionale.exe (dist/Gestionale su Linux).
"""

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

analisi = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    # templates e static vanno portati dentro: Flask li cerca in sys._MEIPASS.
    # modelli_email: le informative della regola gia' pronta (preparazione endoscopie);
    # dati: comuni e stati esteri per il codice fiscale (codice_fiscale.py);
    # certifi: l'elenco dei certificati di Mozilla, per riconoscere i siti anche
    # quando l'elenco di Windows non ha ancora una radice nuova (comune.contesto_tls)
    datas=[('templates', 'templates'), ('static', 'static'), ('modelli_email', 'modelli_email'), ('dati', 'dati')]
    + collect_data_files('certifi'),
    # PyInstaller non li trova da solo, sono importati a runtime
    hiddenimports=[
        'waitress', 'waitress.server',
        'sqlalchemy.dialects.sqlite', 'sqlalchemy.sql.default_comparator',
        'openpyxl', 'openpyxl.drawing.image',
        'PIL.Image', 'PIL._imaging',
        # i PDF (report_sale.py, dalla 1.12.8): reportlab si importa dentro le funzioni, qui per sicurezza
        'reportlab', 'reportlab.pdfgen.canvas', 'reportlab.platypus', 'reportlab.pdfbase.ttfonts',
        'reportlab.lib.pagesizes', 'reportlab.lib.styles',
    ]
    # il QR di Configura → Cruscotto online: reportlab carica gli altri codici a barre da un testo, e PyInstaller non
    # li vede. Senza, «Mostra il collegamento» darebbe errore solo nel programma installato
    + collect_submodules('reportlab.graphics.barcode'),
    hookspath=[],
    runtime_hooks=[],
    excludes=['tkinter', 'unittest', 'pydoc', 'doctest', 'test',
              'numpy', 'pandas', 'matplotlib', 'scipy',
              # driver di altri database che SQLAlchemy elenca: non servono,
              # e senza escluderli la compilazione stampa avvisi che sembrano errori
              'pysqlite2', 'MySQLdb', 'psycopg2'],
    noarchive=False,
)
pyz = PYZ(analisi.pure)

esecutivo = EXE(
    pyz,
    analisi.scripts,
    analisi.binaries,
    analisi.datas,
    [],
    name='Gestionale',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,          # nessuna finestra: gli errori vanno su gestionale.log
    disable_windowed_traceback=False,
    icon='static/icona.ico',
)
