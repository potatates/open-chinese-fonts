"""Remove fonts from the data files without reformatting them.

Usage: similarity/.venv/bin/python similarity/scripts/drop_fonts.py <id> [<id> ...]

Edits fonts.json, sources.json, measured.json, name-subsets.json and added.json
by cutting each font's block out of the text, then checks every file still parses.
Re-run build_similar.py afterwards. Files already uploaded to R2 are left alone.
"""
import json, re, sys

ids = sys.argv[1:]


def cut_array_item(text, id_):
    # fonts.json: "  {\n    \"id\": \"x\", ... \n  }" plus the comma before or after it
    start = text.find('  {\n    "id": "%s"' % id_)
    if start < 0:
        return text
    end = text.index('\n  }', start) + 4
    if text[end] == ',':
        end += 1
    elif text[start - 2] == ',':
        start -= 2
    return text[:start].rstrip('\n') + '\n' + text[end:].lstrip('\n')


def cut_dict_key(text, id_):
    # a top-level or nested key whose value is an object or a scalar on one or more lines
    m = re.search(r'\n(\s*)"%s": ' % re.escape(id_), text)
    if not m:
        return text
    start, indent = m.start(), m.group(1)
    i = m.end()
    if text[i] in '{[':
        depth, j, instr = 0, i, False
        while True:
            ch = text[j]
            if instr:
                if ch == '\\': j += 1
                elif ch == '"': instr = False
            elif ch == '"': instr = True
            elif ch in '{[': depth += 1
            elif ch in '}]':
                depth -= 1
                if depth == 0: break
            j += 1
        end = j + 1
    else:
        end = re.compile(r'[,\n}]').search(text, i).start()
    if text[end] == ',':
        end += 1
    else:  # last key: drop the comma before it
        k = start - 1
        while text[k] in ' \n': k -= 1
        if text[k] == ',':
            start = k
    return text[:start] + text[end:]


def cut_inline_key(text, id_):
    # one-line dicts like name-subsets.json: "id":{...},
    m = re.search(r'"%s":' % re.escape(id_), text)
    if not m:
        return text
    return cut_dict_key(text[:m.start()] + '\n' + text[m.start():], id_).replace('{\n', '{', 1) if False else _inline(text, m)


def _inline(text, m):
    i, depth, instr = m.end(), 0, False
    j = i
    while True:
        ch = text[j]
        if instr:
            if ch == '\\': j += 1
            elif ch == '"': instr = False
        elif ch == '"': instr = True
        elif ch in '{[': depth += 1
        elif ch in '}]':
            depth -= 1
            if depth == 0: break
        j += 1
    start, end = m.start(), j + 1
    if text[end] == ',':
        end += 1
    elif text[start - 1] == ',':
        start -= 1
    return text[:start] + text[end:]


FILES = {
    'src/data/fonts.json': cut_array_item,
    'similarity/sources.json': cut_dict_key,
    'similarity/measured.json': cut_dict_key,
    'src/data/added.json': cut_dict_key,
    'src/data/name-subsets.json': cut_inline_key,
}

for path, cut in FILES.items():
    text = open(path, encoding='utf-8').read()
    before = text
    for id_ in ids:
        # measured.json has the id twice (cache key and data); loop until gone
        for _ in range(5):
            new = cut(text, id_)
            if new == text: break
            text = new
    json.loads(text)
    if text != before:
        open(path, 'w', encoding='utf-8').write(text)
        print('edited', path)
for path in FILES:
    left = [i for i in ids if '"%s"' % i in open(path, encoding='utf-8').read()]
    if left:
        print('still mentions', left, 'in', path)
