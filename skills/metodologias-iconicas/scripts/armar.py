"""Revisa las fichas y arma los archivos que salen de ellas.

  python scripts/armar.py            regenera personajes/*.md, charlas/*.md, indice.json, indice.md, NOVEDADES.md y las listas de los README y SKILL
  python scripts/armar.py --revisar  no escribe nada: avisa si algo no coincide
  python scripts/armar.py --nuevo ada-lovelace             crea su ficha y su charla vacías, para completar
  python scripts/armar.py --nuevo ada-lovelace --ficcion   lo mismo, para un personaje inventado

Solo usa la biblioteca estándar de Python 3.9 o posterior.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
EN_REPO = "skills/metodologias-iconicas/"
# El repo que rodea a la skill, con las portadas. Si instalaron solo la skill, no está.
REPO = next((r for r in [RAIZ.parents[1]] if (r / ".claude-plugin" / "plugin.json").exists() and r / "skills" / RAIZ.name == RAIZ), None)
MARCA = {"confirmado": "✅ Confirmado", "terceros": "🟡 Terceros", "ficcion": "🎭 Ficción"}
BLOQUE = "<!-- {}:inicio -->\n", "<!-- {}:fin -->"
TIPOS = {"object": dict, "array": list, "string": str, "boolean": bool}


def leer(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"❌ {ruta.relative_to(RAIZ).as_posix()}: JSON mal escrito en la línea {e.lineno}")


def errores(dato, regla, defs, donde):
    """Aplica la parte de JSON Schema que usa esquema.json."""
    if "$ref" in regla:
        regla = defs[regla["$ref"].rsplit("/", 1)[1]]
    if "enum" in regla:
        return [] if dato in regla["enum"] else [f"{donde}: «{dato}» no está entre {regla['enum']}"]
    if not isinstance(dato, TIPOS[regla["type"]]):
        return [f"{donde}: tiene que ser {regla['type']}"]
    if isinstance(dato, str) and not dato.strip():
        return [f"{donde}: está vacío"]
    if isinstance(dato, str) and "COMPLETAR" in dato:
        return [f"{donde}: falta completarlo"]
    if donde.endswith(".actualizado") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dato):
        return [f"{donde}: la fecha va como AAAA-MM-DD"]
    if isinstance(dato, str) and (donde.endswith(".url") or ".fuentes[" in donde) and not dato.startswith("https://"):
        return [f"{donde}: el link tiene que empezar con https://"]
    lista = []
    if isinstance(dato, dict):
        campos = regla.get("properties", {})
        lista += [f"{donde}: falta «{c}»" for c in regla.get("required", []) if c not in dato]
        if regla.get("additionalProperties") is False:
            lista += [f"{donde}: sobra «{c}»" for c in dato if c not in campos]
        for c, valor in dato.items():
            if c in campos:
                lista += errores(valor, campos[c], defs, f"{donde}.{c}")
    elif isinstance(dato, list):
        if len(dato) < regla.get("minItems", 0):
            lista.append(f"{donde}: tiene {len(dato)} y hacen falta {regla['minItems']} o más")
        for i, valor in enumerate(dato):
            nombre = valor.get("id", i) if isinstance(valor, dict) else i
            lista += errores(valor, regla.get("items", {}), defs, f"{donde}[{nombre}]")
    return lista


def tabla(titulos, filas):
    return ["| " + " | ".join(f) + " |" for f in [titulos, ["---"] * len(titulos), *filas]]


def es_ficcion(p):
    return any(m["certeza"] == "ficcion" for m in p["metodos"])


def renglon(p, charlas):
    """Un personaje en la lista: emoji, nombre y a qué se dedicaba."""
    s = f"- {p['emoji']} **{p['persona']}**" + (" (ficción)" if es_ficcion(p) else "")
    if p["slug"] not in charlas:  # ya quedó anotado como falla
        return s
    quien = charlas[p["slug"]]["quien_es"]["texto"].split(".")[0]
    return f"{s}: {quien[0].lower()}{quien[1:]}"


def poner(texto, nombre, contenido):
    """Reemplaza lo que hay entre las dos marcas de un bloque."""
    inicio, fin = (m.format(nombre) for m in BLOQUE)
    antes, resto = texto.split(inicio)
    return antes + inicio + contenido + fin + resto.split(fin)[1]


def largo_descripcion(texto):
    """Cuánto mide la descripción de SKILL.md. Es fija: no nombra a todos, así no crece con cada personaje."""
    return len(" ".join(texto.split("description: >-\n", 1)[1].split("\nlicense:", 1)[0].split()))


TITULOS = {"personaje": "Personaje nuevo", "persona_viva": "Qué pasó con alguien que está vivo", "skill": "Mejora"}
DIAS_SIN_MIRAR = 30


def errores_novedades(n, personajes, charlas):
    """Cada novedad lleva fecha, y si habla de una persona viva, fuente."""
    lista = []
    for x in n["novedades"]:
        donde = f"novedades.json: «{x['titulo']}»"
        if x["fecha"] > date.today().isoformat():
            lista.append(f"{donde}: la fecha es futura")
        if x["tipo"] != "skill" and x.get("slug") not in personajes:
            lista.append(f"{donde}: no existe el personaje «{x.get('slug')}»")
        if x["tipo"] == "persona_viva":
            if "fuente" not in x:
                lista.append(f"{donde}: sin fuente no va")
            if x.get("slug") in charlas and not charlas[x["slug"]]["vive"]:
                lista.append(f"{donde}: esa persona no está viva")
    fechas = [x["fecha"] for x in n["novedades"]]
    if fechas != sorted(fechas, reverse=True):
        lista.append("novedades.json: van de la más nueva a la más vieja")
    return lista


def fecha_corta(f):
    return f"{int(f[8:])}/{int(f[5:7])}/{f[:4]}"


def linea_novedad(x, emojis):
    quien = f"{emojis[x['slug']]} " if "slug" in x else "🛠 "
    fuente = f" [Fuente]({x['fuente']['url']})" if "fuente" in x else ""
    return f"- **{fecha_corta(x['fecha'])}** · {quien}**{x['titulo']}.** {x['que']}{' ' + x['aclaracion'] if 'aclaracion' in x else ''}{fuente}"


def novedades_md(n, emojis):
    s = ["# Novedades", "", "Lo último de la skill: personajes nuevos, mejoras y lo que van haciendo los que están vivos.", ""]
    mes = ""
    for x in n["novedades"]:
        if x["fecha"][:7] != mes:
            mes = x["fecha"][:7]
            s += [f"## {int(mes[5:])}/{mes[:4]}", ""]
        s += [linea_novedad(x, emojis), ""]
    return "\n".join(s).rstrip() + "\n"


def ficha_md(p):
    s = [f"# {p['emoji']} {p['persona']} · métodos de trabajo", "",
         f"Versión {p['version']} · {p['actualizado']} · Generado desde `{p['slug']}.json`: los cambios se hacen ahí.", "",
         "**Leyenda:** 🎭 escena de ficción. La prueba es el caso real que la acompaña." if es_ficcion(p) else
         "**Leyenda:** ✅ lo dijo o escribió esa persona · 🟡 lo cuenta otro: confirmar antes de citar textual.", ""]
    if "nota_citas" in p:
        s += [p["nota_citas"], ""]
    s += ["## Índice", ""]
    s += [f"{i}. {m['metodo']} · {MARCA[m['certeza']]}" for i, m in enumerate(p["metodos"], 1)] + [""]
    for m in p["metodos"]:
        s += [f"## {m['metodo']}", "", f"{MARCA[m['certeza']]} · {m['categoria']} · {m['tipo']} · `{m['id']}`", ""]
        if "caso_real" in m:
            c = m["caso_real"]
            s += [f"**Caso real:** {c['que_paso']} [{c['titulo']}]({c['url']}) · {c['fecha']}", ""]
        s += [m["descripcion"], ""]
        if "cita" in m:
            s += [f"> {m['cita']}", ""]
        if "pasos" in m:
            s += [f"{i}. {x}" for i, x in enumerate(m["pasos"], 1)] + [""]
        s += [f"- **Cómo aplicarlo:** {m['como_aplicarlo']}", f"- **Cuándo usarlo:** {m['cuando_usarlo']}"]
        if "cuando_no" in m:
            s.append(f"- **Cuándo no:** {m['cuando_no']}")
        s += [f"- ⚠️ {a}" for a in m["advertencias"]]
        f = m["fuente"]
        s += [f"- **Fuente:** [{f['titulo']}]({f['url']}) · {f['fecha']}", ""]
    if p.get("habitos"):
        s += ["## Hábitos documentados", ""] + tabla(
            ["Hábito", "Qué hay", "Certeza", "¿Copiar?"],
            [[f"[{h['habito']}]({h['fuente']['url']})", h["detalle"], MARCA[h["certeza"]], "Sí" if h["copiar"] else "No"]
             for h in p["habitos"]]) + [""]
    s += ["## Lo que no se copia", ""] + tabla(
        ["Falla", "Qué pasó", "Regla", "Fuentes"],
        [[n["falla"], n["hecho"], n["regla"], " · ".join(f"[{i}]({u})" for i, u in enumerate(n["fuentes"], 1)) or "Inferencia propia"]
         for n in p["no_copiar"]]) + [""]
    s += ["## Mitos (excluidos)", ""] + [f"- ❌ {x['mito']}: {x['estado']}" for x in p["mitos"]]
    return "\n".join(s) + "\n"


TEMAS = {"infancia": "**De chico**", "casa": "**Familia y casa**", "amigos": "**Amigos**", "gustos": "**Gustos**",
         "dia_comun": "**Un día cualquiera**", "trabajo": "**Trabajo**", "error": "**Lo que le salió mal**"}


OPINA = {"plata": "Plata", "trabajo": "Trabajo", "gente": "La gente", "familia": "Familia", "educacion": "Educación", "religion": "Religión", "ciencia": "Ciencia y técnica",
         "arte": "Arte", "colegas": "Colegas", "poder": "Mandar", "politica_de_su_epoca": "Política de su época", "fracaso": "Los errores"}


def charla_md(c, p, recientes=()):
    marca = {**MARCA, "inferencia": "💭 Inferencia nuestra", "propia": "✍️ Escrita por nosotros"}
    fuentes = []

    def nota(x):
        """El número de la fuente, que se lista al final."""
        if "fuente" not in x:
            return ""
        f = x["fuente"]
        s = f"[{f['titulo']}]({f['url']}) · {f['fecha']}"
        if s not in fuentes:
            fuentes.append(s)
        return f" [{fuentes.index(s) + 1}]"

    voz = c["voz"]
    s = [
        f"# {p['emoji']} {p['persona']} · cómo habla", "",
        f"- **Así empieza cada mensaje:** {p['emoji']} **{p['persona']}:**", f"- **Sabe hasta:** {c['sabe_hasta']}.",
        *(["- **Está vivo:** sus opiniones son solo las de «Qué piensa». Sus errores los contás vos, fuera del personaje."] if c["vive"] else []),
        f"- **Quién es:** {c['quien_es']['texto']}{nota(c['quien_es'])}", "",
        "## Voz", "",
        f"- **Cómo arma lo que dice:** {voz['forma']}", f"- **Qué mira primero:** {voz['mira_primero']}", "",
        *(["Así suena. Es para agarrar el ritmo: no lo repitas ni lo cites.", ""] if voz["muestras"]
          else ["No encontramos una muestra de su voz con fuente firme.", ""]),
        *[f"- {marca[m['certeza']][0]} «{m['texto']}» {m['que_muestra']}{nota(m)}" for m in voz["muestras"]], "",
        "## Cómo es", "",
        *[f"- **{r['tipo'].replace('caracter', 'carácter').capitalize()}:** {r['en_la_charla']} *Qué se sabe:* {r['que']} {marca[r['certeza']][0]}{nota(r)}" for r in c["rasgos"]], "",
        "## Qué piensa", "", "Son opiniones suyas: las dice como propias, con otras palabras, y las discute.", "",
        *[f"- **{OPINA[o['tema']]}:** {o['que']} {marca[o['certeza']][0]}{nota(o)}" for o in c["opiniones"]], "",
        *(["## Qué pasó hace poco", "", "Hechos públicos, con su fecha. Los cuenta con sus palabras y solo si vienen a cuento, sin sumar motivos, opiniones ni planes.", "",
           *[f"- {fecha_corta(x['fecha'])}: {x['que']}{nota(x)}" + (f" Esto no lo dice el personaje: si hace falta, sumalo vos aparte. {x['aclaracion']}" if "aclaracion" in x else "") for x in recientes], ""] if recientes else []),
        "## Lo que puede contar de su vida", "", *[f"- {t}\n" + "\n".join(f"  - {marca[d['certeza']][0]} {d['que']}{nota(d)}" for d in c["datos"] if d["tema"] == k)
          for k, t in TEMAS.items() if any(d["tema"] == k for d in c["datos"])], "",
        "## Saludo, verdad y despedida", "", "Pautas nuestras, no frases para copiar.", "",
        f"- **Al saludar:** {c['maneras']['al_saludar']}", f"- **Si preguntan si es una IA:** {c['maneras']['si_preguntan_si_es_ia']}",
        f"- **Al despedirse:** {c['maneras']['al_despedirse']}", "",
        "## Qué no hacer", "", *[f"- {x}" for x in c["no_hacer"]], ""]
    s += ["## Fuentes", "", "Para cuando preguntan de dónde sale algo. ✅ lo dijo o escribió · 🟡 lo cuenta otro · 🎭 ficción · 💭 inferencia nuestra · ✍️ escrita por nosotros.", "",
          *[f"{i}. {f}" for i, f in enumerate(fuentes, 1)], "",
          f"Versión {c['version']} · {c['actualizado']} · Generado desde `{c['slug']}.json`: los cambios se hacen ahí."]
    return "\n".join(s) + "\n"


def indice_md(lista):
    """La versión corta del índice, para elegir un método sin abrir las fichas."""
    s = ["# Índice de métodos y mitos", "", "Generado por `scripts/armar.py`. ✅ confirmado · 🟡 lo cuentan terceros · 🎭 ficción, solo si lo nombran.", "",
         "- [Métodos](#métodos)", "- [Mitos](#mitos)", "", "## Métodos", ""]
    for p in lista:
        s += [f"**{p['persona']}** · `personajes/{p['slug']}.md`", "",
              *[f"- {MARCA[m['certeza']][0]} {m['metodo']}: {m['cuando_usarlo']}" for m in p["metodos"]], ""]
    s += ["## Mitos", ""]
    for p in lista:
        s += [f"- ❌ **{p['persona']}:** {x['mito']}" for x in p["mitos"]]
    return "\n".join(s) + "\n"


def bloque(p, charla):
    """La parte del README de un personaje: se abre con un clic."""
    filas = [[MARCA[m["certeza"]][0], f"**{m['metodo']}**", m["cuando_usarlo"]] for m in p["metodos"]]
    return "\n".join([f"<details>\n<summary>{p['emoji']} <strong>{p['persona']}</strong> · {len(filas)} método{'' if len(filas) == 1 else 's'}</summary>", "",
                      *tabla(["", "Método", "Cuándo usarlo"], filas), "",
                      f"[Ver la ficha completa]({EN_REPO}personajes/{p['slug']}.md), con lo que no se copia y los mitos."
                      + (f" [Cómo charla]({EN_REPO}charlas/{p['slug']}.md)." if charla else ""), "", "</details>", ""])


def nuevo(slug, ficcion):
    """Copia las plantillas con el nombre de archivo del personaje nuevo."""
    rutas = [RAIZ / "personajes" / f"{slug}.json", RAIZ / "charlas" / f"{slug}.json"]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        print(f"❌ «{slug}»: usá minúsculas sin acentos, números y guiones, como ada-lovelace")
        return 1
    if any(r.exists() for r in rutas):
        print(f"❌ {slug}: ya existe")
        return 1
    ficha, charla = (leer(RAIZ / "plantillas" / n) for n in ("ficha.json", "charla.json"))
    ficha["slug"] = charla["slug"] = slug
    if ficcion:
        for m in ficha["metodos"]:
            m["certeza"] = m["fuente"]["tipo"] = "ficcion"
            m["caso_real"] = {"que_paso": "COMPLETAR: un hecho real donde esto funcionó", "titulo": "COMPLETAR", "url": "COMPLETAR", "fecha": "COMPLETAR"}
        charla["situacion"] = "ficcion"
        for x in [*charla["datos"], *charla["opiniones"], *charla["rasgos"]]:
            if "fuente" in x:
                x["certeza"] = "ficcion"
        for m in charla["voz"]["muestras"]:
            m.update(texto="COMPLETAR: escrita por vos, sin copiar ni parecerse a un diálogo", certeza="propia")
            del m["fuente"]
    for ruta, dato in zip(rutas, (ficha, charla)):
        ruta.write_text(json.dumps(dato, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"✅ {ruta.relative_to(RAIZ).as_posix()}")
    print("Completá los dos archivos siguiendo referencias/sumar-un-personaje.md y corré scripts/armar.py")
    return 0


def main():
    if "--nuevo" in sys.argv[1:]:
        resto = sys.argv[sys.argv.index("--nuevo") + 1:]
        if not resto:
            print("❌ Falta el nombre: python scripts/armar.py --nuevo ada-lovelace")
            return 1
        return nuevo(resto[0], "--ficcion" in resto)
    revisar = "--revisar" in sys.argv[1:]
    esquema = leer(RAIZ / "esquema.json")
    fallas, salidas, personajes, vistos, reales, ficcion = [], {}, [], set(), [], []
    charlas, emojis, lista = {}, {}, []
    for ruta in sorted((RAIZ / "charlas").glob("*.json")):
        c = leer(ruta)
        malas = errores(c, esquema["$defs"]["charla"], esquema["$defs"], f"charlas/{ruta.name}")
        malas += [f"charlas/{ruta.name}: «{r['que']}»: sin fuente solo puede ser inferencia" for r in ([] if malas else c["rasgos"])
                  if (r["certeza"] == "inferencia") == ("fuente" in r)]
        malas += [f"charlas/{ruta.name}: muestra «{m['texto'][:40]}…»: con fuente, o «propia» si es de ficción" for m in ([] if malas else c["voz"]["muestras"])
                  if (m["certeza"] == "propia") == ("fuente" in m) or (m["certeza"] == "propia" and c["situacion"] != "ficcion")]
        malas += [f"charlas/{ruta.name}: muestra «{m['texto'][:40]}…»: pasa de 30 palabras" for m in ([] if malas else c["voz"]["muestras"])
                  if len(m["texto"].split()) > 30]
        if not (RAIZ / "personajes" / ruta.name).exists():
            malas.append(f"charlas/{ruta.name}: no existe personajes/{ruta.name}: creala o borrá esta charla")
        elif not malas and c["slug"] != ruta.stem:
            malas.append(f"charlas/{ruta.name}: el slug «{c['slug']}» no coincide con el nombre del archivo")
        if not malas and c["vive"] != (c["situacion"] == "vivo"):
            malas.append(f"charlas/{ruta.name}: «vive» y «situacion» no coinciden")
        fallas += malas
        if not malas and (c["situacion"] == "ficcion") != any(r["certeza"] == "ficcion" for r in c["rasgos"]):
            malas.append(f"charlas/{ruta.name}: situación y rasgos no coinciden en si es ficción")
            fallas += malas
        if not malas:
            charlas[ruta.stem] = c
    for ruta in sorted((RAIZ / "personajes").glob("*.json")):
        p = leer(ruta)
        malas = errores(p, esquema, esquema["$defs"], ruta.name)
        if malas:
            fallas += malas
            continue
        if p["slug"] != ruta.stem:
            fallas.append(f"{ruta.name}: el slug «{p['slug']}» no coincide con el nombre del archivo")
        for m in p["metodos"]:
            if m["id"] in vistos:
                fallas.append(f"{ruta.name}: id repetido «{m['id']}»")
            vistos.add(m["id"])
            if m["fuente"]["tipo"] != {"confirmado": "primaria"}.get(m["certeza"], m["certeza"]):
                fallas.append(f"{ruta.name}: «{m['id']}»: certeza {m['certeza']} con una fuente {m['fuente']['tipo']}")
            if (m["certeza"] == "ficcion") != ("caso_real" in m):
                fallas.append(f"{ruta.name}: «{m['id']}»: ficción y caso_real van siempre juntos")
        emoji = p["emoji"].replace("\ufe0f", "")
        if len(p["emoji"]) > 8 or any(ord(x) < 0x2000 for x in emoji):
            fallas.append(f"{ruta.name}: «{p['emoji']}» no es un emoji")
        if emoji in emojis:
            fallas.append(f"{ruta.name}: el emoji {p['emoji']} ya es de {emojis[emoji]}")
        emojis[emoji] = p["persona"]
        salidas[ruta.with_suffix(".md")] = ficha_md(p)
        if ruta.stem in charlas:
            salidas[RAIZ / "charlas" / f"{ruta.stem}.md"] = charla_md(charlas[ruta.stem], p)
        if ruta.stem not in charlas and not any(f.startswith(f"charlas/{ruta.name}") for f in fallas):
            fallas.append(f"{ruta.name}: falta charlas/{ruta.name}")
        cuando = {m["cuando_usarlo"]: m["metodo"] for x in lista for m in x["metodos"]}
        fallas += [f"{ruta.name}: «{m['metodo']}» se usa igual que «{cuando[m['cuando_usarlo']]}»" for m in p["metodos"] if m["cuando_usarlo"] in cuando]
        lista.append(p)
        (ficcion if es_ficcion(p) else reales).append(bloque(p, ruta.stem in charlas))
        personajes.append({
            "persona": p["persona"], "emoji": p["emoji"], **({"solo_si_lo_nombran": True} if es_ficcion(p) else {}), "ficha": f"personajes/{ruta.name}", "lectura": f"personajes/{ruta.stem}.md",
            **({"charla": f"charlas/{ruta.stem}.md"} if ruta.stem in charlas else {}),
            "metodos": [{c: m[c] for c in ("id", "metodo", "categoria", "certeza", "cuando_usarlo")} for m in p["metodos"]],
            "mitos": [f"{x['mito']}: {x['estado']}" for x in p["mitos"]]})
    emoji_de = {p["slug"]: p["emoji"] for p in lista}
    novedades = leer(RAIZ / "novedades.json")
    malas = errores(novedades, esquema["$defs"]["novedades"], esquema["$defs"], "novedades.json")
    malas = malas or errores_novedades(novedades, emoji_de, charlas)
    fallas += malas
    if not malas:
        for slug, c in charlas.items():
            if c["vive"] and slug in emoji_de:
                recientes = [x for x in novedades["novedades"] if x["tipo"] == "persona_viva" and x["slug"] == slug][:5]
                salidas[RAIZ / "charlas" / f"{slug}.md"] = charla_md(c, next(p for p in lista if p["slug"] == slug), recientes)
                mirado = novedades["revisado"].get(slug)
                if not mirado:
                    fallas.append(f"novedades.json: {slug} está vivo y falta su fecha en «revisado»")
                elif (date.today() - date.fromisoformat(mirado)).days > DIAS_SIN_MIRAR:
                    print(f"⚠️ {slug}: está vivo y no se miran sus novedades desde el {fecha_corta(mirado)}")
        if REPO:
            salidas[REPO / "NOVEDADES.md"] = novedades_md(novedades, emoji_de)
    salidas[RAIZ / "indice.json"] = json.dumps(
        {"skill": "metodologias-iconicas", "personajes": personajes}, ensure_ascii=False, indent=2) + "\n"
    salidas[RAIZ / "indice.md"] = indice_md(sorted(lista, key=es_ficcion))
    quienes = "\n".join(renglon(p, charlas) for p in sorted(lista, key=es_ficcion)) + "\n"
    metodos = "\n".join(
        [f"**{len(vistos)} métodos de {len(personajes)} personajes.** Tocá un nombre para ver los suyos.", "", *reales]
        + (["### 🎭 Personajes de ficción", "", "Cada escena va con un caso real que la respalda: la prueba es el caso, no la escena.", "", *ficcion] if ficcion else []))
    ultimas = "" if malas else "\n".join(linea_novedad(x, emoji_de) for x in novedades["novedades"][:4]) + "\n"
    en_ingles = " · ".join(f"{p['emoji']} {p.get('persona_en', p['persona'])}" for p in sorted(lista, key=es_ficcion)) + "\n"
    for nombre, partes in {"README.md": {"personajes": quienes, "novedades": ultimas, "metodos": metodos}, "README.en.md": {"personajes": en_ingles},
                           "SKILL.md": {"personajes": quienes}}.items():
        base = RAIZ if nombre == "SKILL.md" else REPO
        if not base:
            continue
        texto = (base / nombre).read_text(encoding="utf-8")
        for bloque_, contenido in partes.items():
            texto = poner(texto, bloque_, contenido)
        if nombre == "SKILL.md":
            largo = largo_descripcion(texto)
            if largo > 1024:
                fallas.append(f"SKILL.md: la descripción tiene {largo} caracteres y el máximo es 1024: acortala")
            version = re.search(r'version: "([^"]+)"', texto).group(1)
            if REPO and leer(REPO / ".claude-plugin" / "plugin.json")["version"] != version:
                fallas.append(f".claude-plugin/plugin.json: la versión no es {version}, la de SKILL.md")
        salidas[base / nombre] = texto
    if not fallas:
        for ruta, texto in salidas.items():
            if not revisar:
                ruta.write_text(texto, encoding="utf-8", newline="\n")
            elif not ruta.exists() or ruta.read_text(encoding="utf-8") != texto:
                fallas.append(f"{ruta.name}: está desactualizado, corré scripts/armar.py")
    fallas += [f"{x.relative_to(RAIZ).as_posix()}: sobra, no tiene su .json" for d in ("personajes", "charlas")
               for x in sorted((RAIZ / d).glob("*.md")) if not x.with_suffix(".json").exists()]
    sin_completar = {}
    for f in [x for x in fallas if x.endswith(": falta completarlo")]:
        archivo, campo = f[:-len(": falta completarlo")].split(".json", 1)
        sin_completar.setdefault(archivo, []).append(campo.lstrip("."))
        fallas.remove(f)
    fallas += [f"{a}.json: falta completar {len(c)} campos: {', '.join(c)}" for a, c in sin_completar.items()]
    for f in fallas:
        print("❌", f)
    if not fallas:
        print(f"✅ {len(personajes)} personaje(s) y {len(vistos)} métodos en orden")
    return 1 if fallas else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
