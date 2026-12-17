"""Aplica a tradução pt-BR sobre o código original (só na cópia usada para gerar o APK).

dict/<Arquivo>.kt.tsv: inglês<TAB>português.
Linhas que começam com "=" trocam o trecho exato de código (plurais, textos com aspas dentro).
Falha se um texto não for mais encontrado, para nunca publicar tradução pela metade sem aviso.
"""
import sys, re, pathlib

here = pathlib.Path(__file__).parent
android = pathlib.Path(sys.argv[1]) / 'src/crates/capcraft-android/android'
src = android / 'app/src/main/java'
# linhas em que o texto é identificador da lógica, nunca texto de tela
SKIP = re.compile(r'\bin setOf\(|\.category\b|^\s*(import|package|//|\*|/\*)')
errors, total = [], 0

for tsv in sorted((here / 'dict').glob('*.tsv')):
    name = tsv.name[:-4]
    files = list(src.rglob(name))
    if len(files) != 1:
        errors.append(f'{name}: arquivo não encontrado')
        continue
    lines = files[0].read_text(encoding='utf-8').split('\n')
    for row in tsv.read_text(encoding='utf-8').splitlines():
        en, pt = row.split('\t')
        if en.startswith('='):
            old, new = en[1:], pt
        else:
            old, new = f'"{en}"', f'"{pt}"'
        hits = 0
        for i, line in enumerate(lines):
            if not SKIP.search(line):
                hits += line.count(old)
                lines[i] = line.replace(old, new)
        if not hits:
            errors.append(f'{name}: não encontrado: {old}')
        total += hits
    files[0].write_text('\n'.join(lines), encoding='utf-8')

# busca sem acento em todas as listas
BUSCA = re.compile(r'(\(PT\[it\.name\] \?: it\.name\)|\b(?:it|p)\.(?:name|label|first|word|family))\.contains\(((?:[^(),]|\(\))+), ignoreCase = true\)')
buscas = 0
for kt in src.rglob('*.kt'):
    linhas = kt.read_text(encoding='utf-8').split('\n')
    for i, linha in enumerate(linhas):
        if '"clone"' not in linha:
            linhas[i], n = BUSCA.subn(r'io.github.artcraftandroid.capcraft.ui.editor.panels.acha(\1, \2)', linha)
            buscas += n
    kt.write_text('\n'.join(linhas), encoding='utf-8')
if buscas < 10:
    errors.append(f'busca sem acento: só {buscas} pontos encontrados')

# arquivos novos, só nossos
destino = src / 'io/github/artcraftandroid/capcraft/ui/editor/panels'
for extra in (here / 'extra').glob('*.kt'):
    (destino / extra.name).write_text(extra.read_text(encoding='utf-8'), encoding='utf-8')

# nomes dos efeitos e rótulos dos ajustes (os ids não mudam)
sys.dont_write_bytecode = True
sys.path.append(str(here))
from efeitos import NOMES, ROTULOS
for toml in sorted((android.parents[1] / 'concat-effects/packages').glob('*/*.toml')):
    def troca(m):
        chave, valor = m.group(1), m.group(2)
        mapa = NOMES if chave == 'name' else ROTULOS
        # nomes em minúscula são casos de teste, não aparecem na tela
        if valor[:1].isupper() and valor not in mapa:
            errors.append(f'{toml.parent.name}: sem tradução: {valor}')
        return f'{chave} = "{mapa.get(valor, valor)}"'
    texto = re.sub(r'^(name|label)\s*=\s*"([^"]*)"', troca, toml.read_text(encoding='utf-8'), flags=re.M)
    toml.write_text(texto, encoding='utf-8')

# identificador próprio, para instalar ao lado do app original
gradle = android / 'app/build.gradle.kts'
code = gradle.read_text(encoding='utf-8')
old_id = 'applicationId = "io.github.artcraftandroid.capcraft"'
if old_id in code:
    gradle.write_text(code.replace(old_id, old_id[:-1] + '.ptbr"'), encoding='utf-8')
else:
    errors.append('build.gradle.kts: applicationId não encontrado')

print(total, 'trechos traduzidos')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
