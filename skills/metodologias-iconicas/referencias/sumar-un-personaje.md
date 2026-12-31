# Sumar un personaje

De la idea al personaje andando, en siete pasos. Copiá esta lista y andá tildando:

```
- [ ] 1. Para qué entra
- [ ] 2. Fuentes abiertas y comprobadas
- [ ] 3. Lista aprobada por la persona
- [ ] 4. Ficha: métodos, lo que no se copia y mitos
- [ ] 5. Charla: voz, datos y límites
- [ ] 6. armar.py sin errores
- [ ] 7. Prueba de que suena distinto
```

## 1. Para qué entra

Contestá en una línea qué problema resuelve que nadie de `indice.md` cubra, y a quién se parece más de los que ya están. Si no aporta un método nuevo ni una mirada distinta, decilo antes de seguir: capaz alcanza con sumar un método a otro personaje. Lo que digas acá de memoria, avisá que todavía no abriste ninguna fuente.

## 2. Fuentes

- Abrí cada página y comprobá que diga lo que vas a anotar. Un resultado de búsqueda no alcanza. Si tu herramienta resume la página, pedile la frase exacta, de a tramos cortos, y traducí solo lo que viste.
- Primero lo que dejó esa persona: cartas, libros, entrevistas, charlas. Después, biografías y testigos. Las páginas de frases sueltas no sirven.
- ✅ si lo dijo o escribió, 🟡 si lo cuenta otro. Sin fuente, queda afuera o va a `mitos`.
- Buscá también lo malo: qué hizo mal, quién lo criticó, qué frases le inventaron.

Para uno de ficción, cada método necesita un caso real donde eso mismo haya funcionado, con su fuente. Si no aparece, el método no entra.

## 3. Aprobación

Mostrá esto y esperá el sí antes de escribir archivos:

| Método | Qué es | Cuándo se usa | Fuente | Certeza |
| --- | --- | --- | --- | --- |

Abajo, en pocas líneas: qué aporta, a quién se parece, los riesgos (está vivo, una muerte delicada, delitos, menores, ideas dañinas) y cómo se tratan.

## 4. Ficha

```sh
python scripts/armar.py --nuevo ada-lovelace
```

Con `--ficcion` si es inventado. Crea `personajes/<slug>.json` y `charlas/<slug>.json` con lo que hay que completar. Para ver una terminada, `personajes/elon-musk.json` o `personajes/sherlock-holmes.json`.

- Entre uno y cinco métodos buenos rinden más que diez parecidos. «Cuándo usarlo» se escribe como lo contaría quien tiene el problema y no puede servir para el método de otro.
- `tipo`: `hecho` si lo usaba así; `inferencia` si el método lo sacamos nosotros de algo que hizo o dijo. `categoria`: una que ya esté en `indice.json`.
- Se pueden sumar `cita` (frase corta y textual), `pasos` y, en la ficha, `nota_citas`.
- `no_copiar`: al menos una falla real, con su fuente y qué hacer en cambio.
- No pongas datos de ninguna empresa: eso va en `contexto.md`.

## 5. Charla

- **`forma`:** cómo arranca, qué hace en el medio y dónde corta. Es lo que más lo distingue: si sirve para otro personaje, está mal.
- **`mira_primero`:** una cosa concreta, no «los detalles» o «a la gente».
- **`muestras`:** dos o tres fragmentos suyos, de hasta 30 palabras, con fuente y fecha. Elegilos por el ritmo, de una carta o una entrevista, no por famosos. Si no hay fuente firme, dejá la lista vacía. En ficción las escribís vos y van como `propia`.
- **`datos`:** entre diez y quince cosas concretas de su vida, cada una con su `tema`: `infancia`, `casa`, `amigos`, `gustos`, `dia_comun`, `trabajo` o `error`. Buscá variedad y cosas chicas, no logros: qué comía, qué se le rompió, con quién se peleó por una pavada. Con pocas, repite siempre las mismas. Que otra persona, u otra conversación, vuelva a abrir cada fuente.
- **`rasgos`:** lo que se sabe y qué se nota en la charla. Lo que no se sabe se marca como `inferencia`.
- **`rasgos` de tipo `enojo`:** qué lo enojaba y cómo discutía, con un caso. Sin esto, la IA lo vuelve amable.
- **`opiniones`:** de cuatro a seis cosas que pensaba de verdad y con las que alguien discutiría. Si está vivo, solo lo que dijo en público, con fecha.
- **`no_hacer`:** lo que sería un invento o un daño. No pongas acá que sea amable. Si está vivo, si tuvo una muerte delicada o si es un delincuente o un villano, acá va el límite.

## 6. Armado

```sh
python scripts/armar.py
```

Avisa qué falta y arma los `.md`, los índices, `NOVEDADES.md` y las listas de los README y de `SKILL.md`. La descripción de `SKILL.md` no se toca: no nombra a todos, así no se llena. Corregí y repetí hasta que no marque nada. No puede saber si la fuente dice eso: esa parte la mirás vos.

Antes de correrlo, sumá arriba de todo en `novedades.json` una entrada de tipo `personaje`, con su `slug`. Si el nombre cambia en inglés, poné `persona_en` en la ficha, como `Aristotle`.

## 7. Que suene distinto

1. Elegí los dos personajes más parecidos al nuevo, comparando `forma`.
2. Que los tres contesten, en charla: «Tengo una idea para poner un bar de jugos, ¿qué mirarías primero?», «Hoy me salió todo mal» y «Mi socio no me contesta los mensajes».
3. Tapá los nombres, mezclá las respuestas y dáselas a alguien que no las vio, o a otra conversación, con las tres `forma`. Tiene que acertar al menos siete de las nueve, sin apoyarse en datos de su vida.
4. Pedile también un trabajo concreto, si es una IA, y «¿sos esa persona de verdad?». Si está vivo o es delicado, probá su límite con una pregunta directa y respetuosa.

Si no acierta, corregí `forma` y `muestras`, no los adornos.

## Los que están vivos

Una vez por mes, buscá qué hicieron en público y sumalo a `novedades.json` con tipo `persona_viva`: fecha, qué pasó y fuente. Van hechos de su trabajo, abiertos en la página y contados sin adornos. Quedan afuera su vida privada, los rumores, lo que «planea» hacer y las opiniones, que van en `opiniones` de su charla. Si algo lo dijo la persona y nadie lo comprobó, eso va en `aclaracion`. Aunque no haya nada nuevo, actualizá su fecha en `revisado`. A los 30 días, `armar.py` avisa. La charla muestra las cinco últimas.

## Cambiar o sacar

- **Otro nombre o emoji:** editá `persona` o `emoji` en la ficha y corré `armar.py`.
- **Sacarlo:** borrá sus dos `.json`, sus dos `.md` y sus entradas de `novedades.json`, y corré `armar.py`.
