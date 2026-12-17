"""Barra a publicação quando o original ganha texto que ninguém revisou.

  python3 verificar.py <pasta do original>            confere
  python3 verificar.py <pasta do original> --gravar   marca tudo como revisado
"""
import re, sys, pathlib

here = pathlib.Path(__file__).parent
src = pathlib.Path(sys.argv[1]) / 'src/crates/capcraft-android/android/app/src/main/java'
lista = here / 'conhecidos.txt'
LITERAL = re.compile(r'"((?:[^"\\\n]|\\.)*)"')

textos = set()
for kt in src.rglob('*.kt'):
    for linha in kt.read_text(encoding='utf-8').split('\n'):
        if not linha.strip().startswith(('import', 'package', '//', '*', '/*')):
            textos.update(t for t in LITERAL.findall(linha) if re.search(r'[A-Za-z]{2}', t))

if '--gravar' in sys.argv:
    lista.write_text('\n'.join(sorted(textos)) + '\n', encoding='utf-8')
    sys.exit()

novos = sorted(textos - set(lista.read_text(encoding='utf-8').split('\n')))
if novos:
    print('Textos novos sem revisão:')
    print('\n'.join(novos))
    sys.exit(1)
