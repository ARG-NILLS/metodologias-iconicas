![Metodologías icónicas. Métodos de gente icónica, con fuente, para tu problema.](assets/banner.png)

# Metodologías icónicas

**Una skill para charlar y trabajar con personajes históricos en tu IA.** Están Einstein, San Martín, Marie Curie, Steve Jobs y más de veinte en total. Cada uno trae sus métodos y modelos mentales, su forma de hablar y la fuente de cada cosa.

[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-111111)](LICENSE) [![Formato Agent Skills](https://img.shields.io/badge/formato-Agent%20Skills-111111)](https://agentskills.io) [![Gratis](https://img.shields.io/badge/precio-gratis-111111)](LICENSE)

**Español** · [English](README.en.md)

[Instalar](#-instalar) · [Novedades](#-novedades) · [El equipo](#-el-equipo) · [Trabajar](#-trabajar) · [Charlar](#-charlar) · [Métodos](#-métodos) · [Preguntas](#-preguntas-frecuentes)

Le escribimos «Elon, mi local de comidas tiene 64 platos en la carta y la cocina explota. Arreglalo». Esto es parte de lo que contestó:

> 🚀 **Elon Musk:** El factor limitante no es la cocina, son los 64 platos. No compres otro horno ni tomes gente todavía: primero borrá. Objetivo: 24.
>
> **Esta noche**
> - Sacá los 15 o 20 que menos salen. Alcanza con que el salón diga «hoy no está» y con pausarlos en las apps de delivery.
> - Poné a alguien a anotar dónde se juntan las comandas: plancha, horno, fritura o armado. Esa es la estación que manda.
>
> […]
>
> **Cómo quedaría**
>
> 5 entradas, 15 principales y 4 postres. Cada ingrediente fresco tiene que aparecer en dos platos o más, y no más de un tercio de los principales puede pasar por la estación trabada.

👉 [La respuesta completa](ejemplos/README.md#elon-achica-una-carta), con la planilla para decidir, el calendario y los textos para el equipo.

## 📥 Instalar

Pedíselo a tu IA, si puede instalar skills:

```text
Instalame esta skill: https://github.com/ARG-NILLS/metodologias-iconicas
```

O hacelo vos en Claude Code:

```sh
claude plugin marketplace add ARG-NILLS/metodologias-iconicas
claude plugin install metodologias-iconicas@arg-nills
```

Después escribile «hablame como San Martín» o «Munger, ¿por dónde se cae este plan?». Si no nombrás a nadie ni pedís un método, la skill no se mete.

<details>
<summary><strong>Claude en la web o la app</strong></summary>

1. Activá la ejecución de código en **Settings → Capabilities**. En una cuenta de equipo, lo hace quien la administra.
2. Descargá el repo con **Code → Download ZIP** y descomprimilo.
3. Adentro, entrá en `skills`, comprimí la carpeta `metodologias-iconicas` y subila como skill. Los pasos del menú están en la [ayuda de Claude](https://support.claude.com/en/articles/12512180-use-skills).

</details>

<details>
<summary><strong>Codex, Cursor u otra IA que lea Agent Skills</strong></summary>

Usá el instalador de [vercel-labs/skills](https://github.com/vercel-labs/skills) con `ARG-NILLS/metodologias-iconicas`, o copiá la carpeta donde esa herramienta busca sus skills. Nosotros la probamos en Claude. Si la usás en otra, [contanos cómo te fue](https://github.com/ARG-NILLS/metodologias-iconicas/issues).

</details>

<details>
<summary><strong>Copiarla con git</strong></summary>

```sh
git clone https://github.com/ARG-NILLS/metodologias-iconicas.git ~/.claude/skills/metodologias-iconicas
```

En Windows, desde PowerShell:

```powershell
git clone https://github.com/ARG-NILLS/metodologias-iconicas.git "$HOME\.claude\skills\metodologias-iconicas"
```

</details>

## 📰 Novedades

Cada semana estudiamos a dos o tres personas nuevas. A los que están vivos les seguimos lo que hacen en público, con fuente y fecha.

<!-- novedades:inicio -->
- **31/12/2026** · 🛠 **Versión 3.6.0.** Se instala con dos comandos, contesta en el idioma en que le escribís y ahora cuenta qué hicieron hace poco los que están vivos.
- **28/12/2026** · 🛠 **Cinco personajes nuevos.** Entraron Aristóteles, Nietzsche, Jung, Tesla y Confucio, con cinco métodos cada uno.
- **24/11/2026** · 📦 **Bezos y los diseños en 12 horas.** Contó en un evento de Semafor que el equipo de Prometheus, su empresa de inteligencia artificial, diseñó en 12 horas chips y radios que a entre 10 y 20 personas probablemente les llevarían de 6 a 9 meses. La empresa todavía no mostró datos para que alguien de afuera lo compruebe. [Fuente](https://singjupost.com/transcript-jeff-bezos-interview-at-semafors-silicon-valley-the-world/)
- **12/6/2026** · 🚀 **La salida a la bolsa de SpaceX.** SpaceX empezó a cotizar en Nasdaq con el código SPCX y juntó unos 75.000 millones de dólares. Musk se quedó con el 82,4 % de los votos. [Fuente](https://www.cbsnews.com/news/spacex-stock-price-ipo-spcx-initial-public-offering/)
<!-- novedades:fin -->

👉 [Todas las novedades](NOVEDADES.md) · Para que GitHub te avise, tocá **Watch → Custom → Releases**. ¿Falta alguien? [Proponé un personaje](https://github.com/ARG-NILLS/metodologias-iconicas/issues/new?template=personaje.yml).

## 👥 El equipo

<!-- personajes:inicio -->
- 🎩 **Abraham Lincoln**: abogado y presidente de Estados Unidos desde 1861
- 💡 **Albert Einstein**: físico
- 🏺 **Aristóteles**: filósofo griego y maestro
- 🪁 **Benjamin Franklin**: imprentero, inventor y diplomático
- 🌀 **Carl Jung**: médico psiquiatra y escritor suizo
- 🐢 **Charles Darwin**: naturalista
- 🧩 **Charlie Munger**: abogado e inversor
- 🎋 **Confucio**: maestro y pensador chino
- 🚀 **Elon Musk**: empresario
- 🏮 **Florence Nightingale**: enfermera y reformadora de hospitales
- ⚡ **Friedrich Nietzsche**: filósofo y escritor alemán
- 📦 **Jeff Bezos**: empresario
- 🕊️ **Jesús**: maestro de Nazaret y el Dios encarnado
- 🏔️ **José de San Martín**: militar
- 🎨 **Leonardo da Vinci**: pintor, ingeniero y observador de todo
- 🏛️ **Marco Aurelio**: emperador romano y filósofo
- 🧪 **Marie Curie**: física y química
- 🔌 **Nikola Tesla**: inventor e ingeniero eléctrico
- 🫀 **René Favaloro**: cirujano cardíaco
- ⚛️ **J. Robert Oppenheimer**: físico
- 🍎 **Steve Jobs**: empresario
- 🏭 **Taiichi Ohno**: jefe de taller de Toyota
- 🏰 **Walt Disney**: dibujante, productor y creador de parques
- 🔍 **Sherlock Holmes** (ficción): detective consultor de Londres
<!-- personajes:fin -->

Los armamos con cartas, entrevistas, biografías, los Evangelios en el caso de Jesús y los libros de Conan Doyle en el de Sherlock Holmes. Son personajes de IA, no las personas. Si los usás en una app tuya, contale a la gente que del otro lado hay una IA.

## 🛠 Trabajar

Pedile a un personaje lo mismo que le pedirías a alguien del equipo. Hace el trabajo entero y le suma lo que él miraría.

| Para | Decile |
| --- | --- |
| Achicar un plan | «Elon, revisá mi plan y sacá lo que sobra» |
| Preparar una negociación | «Que Franklin me prepare la reunión con el proveedor» |
| Encontrar el riesgo | «Munger, ¿por dónde se cae esto?» |
| Elegir | «Steve, tengo cinco ideas. Dejame una» |
| Contestar un mail difícil | «Lincoln, ayudame a contestar esto» |
| Poder faltar un día | «Nightingale, ordename el local para que ande sin mí» |
| Escuchar dos opiniones | «Que Bezos y Nightingale miren mi lanzamiento» |

Lo que te llevás, como un mail o un documento, sale limpio y listo para usar.

También podés pedir un método sin el personaje: «pasale el algoritmo de Musk a mis servicios».

![Alguien pide automatizar un reporte semanal. La skill aplica el algoritmo en cinco pasos: cuestionar, borrar, simplificar, acelerar y automatizar.](assets/demo.gif)

Es un fragmento de una respuesta real a un pedido inventado. [Versión sin movimiento](assets/demo.png) · [Respuesta completa](ejemplos/README.md#3-automatizar-un-reporte)

👉 [Más pedidos, con su respuesta](ejemplos/README.md)

## 🎭 Charlar

Empezá con «quiero charlar con Marie Curie» o «hablame como San Martín». Cada mensaje arranca con su emoji y su nombre. Para terminar, escribí «salir».

Son como fueron, así que no esperes que te den la razón. Munger te corta, Nietzsche te devuelve la pregunta y Jobs te dice que sobra la mitad. Lo que opinan sale de sus cartas, sus libros o de quienes los trataron.

Lo que cuentan de su vida tiene fuente: preguntá «¿de dónde sale eso?» y te la pasan. Si algo no se sabe, te lo dicen. Los históricos viven en su época, así que explicarle a Lincoln qué es un celular lleva un rato.

👉 [Charlas de ejemplo](ejemplos/README.md#charlas) · [Cómo es cada uno](skills/metodologias-iconicas/charlas)

## 🧠 Métodos

| Marca | Qué quiere decir |
| :-: | --- |
| ✅ | Lo dijo o escribió esa persona |
| 🟡 | Lo cuenta otro. Confirmalo antes de citarlo textual |
| 🎭 | Pasa en un libro. Al lado va un caso real |
| ❌ | Mito: no tiene fuente o está desmentido |

<!-- metodos:inicio -->
**112 métodos de 24 personajes.** Tocá un nombre para ver los suyos.

<details>
<summary>🎩 <strong>Abraham Lincoln</strong> · 1 método</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **La carta que no se manda** | Cuando estás por contestar enojado. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/abraham-lincoln.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/abraham-lincoln.md).

</details>

<details>
<summary>💡 <strong>Albert Einstein</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Probarlo en la cabeza** | Cuando probar de verdad es caro, lento o imposible, y querés encontrar el error antes. |
| ✅ | **Primero la imagen, después las palabras** | Cuando tenés una idea en la cabeza y no te sale explicarla. |
| ✅ | **Simple, sin perder lo importante** | Cuando ya recortaste mucho y no sabés si te pasaste. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/albert-einstein.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/albert-einstein.md).

</details>

<details>
<summary>🏺 <strong>Aristóteles</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Ver si hablan de lo mismo** | Cuando una discusión da vueltas y capaz cada uno entiende otra cosa por la misma palabra, como «urgente» o «terminado». |
| ✅ | **Primero el nudo, después la respuesta** | Cuando leíste o escuchaste diez opiniones que se contradicen y no sabés con cuál quedarte. |
| ✅ | **Tirar para el lado contrario** | Cuando siempre te pasás para el mismo lado: decís a todo que sí, gastás de más o hablás de más. |
| ✅ | **Buscar en qué se sintió menos** | Cuando alguien está furioso con vos y cada explicación que le das lo enoja más. |
| ✅ | **Qué diría el que hizo la regla** | Cuando una regla tuya está bien, pero aplicada a este caso da algo injusto: una devolución fuera de fecha, una falta con motivo. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/aristoteles.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/aristoteles.md).

</details>

<details>
<summary>🪁 <strong>Benjamin Franklin</strong> · 4 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Álgebra moral** | Cuando una decisión tiene muchas razones de los dos lados y cada día pensás distinto. |
| ✅ | **Un hábito por semana** | Cuando querés cambiar varios hábitos y no sostenés ninguno. |
| ✅ | **Desarmar y volver a escribir** | Cuando querés mejorar en un oficio copiando a alguien bueno. |
| ✅ | **Pedir un favor chico** | Cuando querés acercarte a alguien frío o que no te quiere. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/benjamin-franklin.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/benjamin-franklin.md).

</details>

<details>
<summary>🌀 <strong>Carl Jung</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **¿Qué tarea estoy esquivando?** | Cuando tenés clarísimo por qué sos así o de dónde viene el problema, y aun así seguís sin moverte. |
| ✅ | **La palabra que te frena** | Cuando algo de un proyecto o un acuerdo te tiene incómodo y no podés decir qué es. |
| ✅ | **Uno va hacia afuera, el otro hacia adentro** | Cuando con alguien capaz chocás siempre: uno quiere hablarlo ya y el otro se cierra y pide pensarlo. |
| ✅ | **Otro programa para la tarde** | Cuando ya conseguiste lo que buscabas a los veinte o treinta y seguís corriendo igual, pero sin ganas. |
| ✅ | **El sueño, sin diccionario** | Cuando te despertás con un sueño que te queda dando vueltas y estás por buscar en internet qué significa. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/carl-jung.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/carl-jung.md).

</details>

<details>
<summary>🐢 <strong>Charles Darwin</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Anotar enseguida lo que te contradice** | Cuando venís juntando datos hace semanas para confirmar una idea. |
| ✅ | **Una carpeta por tema** | Cuando tenés varios proyectos y las notas quedan perdidas. |
| ✅ | **Borrador feo primero** | Cuando tenés que escribir algo largo y no arrancás. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/charles-darwin.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/charles-darwin.md).

</details>

<details>
<summary>🧩 <strong>Charlie Munger</strong> · 7 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Pensar al revés** | Antes de lanzar o arrancar algo, o cuando no sabés por dónde empezar. |
| ✅ | **Defender la otra postura** | Cuando estás muy seguro, o vas a discutir con alguien que piensa distinto. |
| ✅ | **Mirar los incentivos** | Cuando algo no mejora aunque insistas, o alguien hace lo contrario de lo que pedís. |
| ✅ | **Círculo de competencia** | Cuando te tienta un negocio, un cliente o un tema que no conocés. |
| ✅ | **Quién, qué, dónde, cuándo y por qué** | Al delegar una tarea o escribir una instrucción. |
| ✅ | **Doble análisis** | Al negociar, comprar o responder a una oferta que apura. |
| ✅ | **Lista de control** | Cuando repetís una entrega o publicación y se escapan los mismos errores. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/charlie-munger.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/charlie-munger.md).

</details>

<details>
<summary>🎋 <strong>Confucio</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| 🟡 | **A cada uno, el consejo que le falta** | Cuando le decís lo mismo a todo el equipo y a uno lo ayuda y a otro lo empeora. |
| 🟡 | **Mostrar una esquina y esperar las otras tres** | Cuando explicás algo, te dicen que lo entendieron y al otro día te lo vuelven a preguntar. |
| 🟡 | **Ordenar los nombres** | Cuando arrancás un proyecto con otros y nadie dejó escrito qué es «listo», quién es el responsable ni de qué se ocupa cada uno. |
| 🟡 | **La fama también se revisa** | Cuando todos te hablan pestes, o maravillas, de alguien que estás por contratar o de un socio posible. |
| 🟡 | **Aconsejar bien y saber parar** | Cuando le repetiste lo mismo a un amigo varias veces, no te hace caso y ya se está arruinando la relación. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/confucio.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/confucio.md).

</details>

<details>
<summary>🚀 <strong>Elon Musk</strong> · 15 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **El algoritmo** | Antes de mejorar, acelerar o automatizar un proceso, producto o servicio. |
| ✅ | **Memo de productividad de Tesla (17 abr 2018)** | Al armar el temario de una reunión, escribir un documento, sacar jerga o códigos propios, o fijar una regla interna. |
| ✅ | **Primeros principios** | Al fijar precios, estimar costos o cuestionar «siempre se hizo así». |
| ✅ | **La mejor pieza es ninguna pieza** | Al revisar una entrega, un catálogo o un flujo. |
| ✅ | **Asumí que estás equivocado** | Antes de cerrar una decisión o publicar algo. |
| 🟡 | **Equivocarse sí, estar seguro y equivocado no** | En propuestas, informes y estimaciones. |
| 🟡 | **Solo la física es ley** | Al chocar con una regla interna que frena el trabajo. |
| 🟡 | **Urgencia maníaca** | Cuando hay decisiones abiertas sin fecha o envíos bloqueados. |
| 🟡 | **Índice idiota** | Al revisar márgenes o servicios que tardan más de lo esperado. |
| 🟡 | **Líder con las manos en el trabajo** | Antes de aprobar una entrega. |
| 🟡 | **Saltear niveles** | Cuando un problema se repite o la información llega filtrada. |
| 🟡 | **No pedir lo que no harías** | Al crear una regla o exigencia. |
| 🟡 | **Actitud antes que habilidad** | Al contratar o sumar colaboradores. |
| ✅ | **Árbol semántico** | Al aprender o enseñar un tema nuevo. |
| 🟡 | **Ofensiva concentrada (surge)** | Ante una crisis puntual con fecha. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/elon-musk.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/elon-musk.md).

</details>

<details>
<summary>🏮 <strong>Florence Nightingale</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Que pase también cuando no estás** | Cuando todo sale bien solo cuando estás encima. |
| ✅ | **Preguntas que no traen la respuesta** | Cuando te contestan «todo bien» y después no era así, o vas a hacer una encuesta. |
| ✅ | **Que el dato entre por los ojos** | Cuando tenés los números y nadie te hace caso. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/florence-nightingale.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/florence-nightingale.md).

</details>

<details>
<summary>⚡ <strong>Friedrich Nietzsche</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Cuatro reglas para salir a criticar** | Cuando vas a criticar en público una marca, una moda de tu rubro o a alguien conocido, y no querés que termine en una pelea personal. |
| ✅ | **Varias maneras de frenar un impulso** | Cuando algo te come el tiempo o la plata, como el celular o las compras por impulso, y con proponértelo no alcanza. |
| ✅ | **Poner en fila lo que quisiste de verdad** | Cuando no sabés para qué servís o qué rumbo tomar, y todas las opciones te parecen más o menos iguales. |
| ✅ | **Para qué nació y para qué se usa hoy** | Cuando hay un trámite, un premio o una reunión fija que todos defienden, pero cada uno te da un motivo distinto. |
| ✅ | **Hábitos cortos** | Cuando una rutina que te hacía bien ya te pesa y la seguís nada más que por culpa. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/friedrich-nietzsche.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/friedrich-nietzsche.md).

</details>

<details>
<summary>📦 <strong>Jeff Bezos</strong> · 8 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Puertas de ida y vuelta** | Cuando no sabés cuánto tiempo dedicarle a una decisión. |
| ✅ | **Decidir con el 70 %** | Cuando venís esperando un dato más y la decisión no sale. |
| ✅ | **No estoy de acuerdo, pero me comprometo** | Cuando una discusión entre personas del equipo no se destraba. |
| ✅ | **Memo leído en silencio** | Cuando una reunión tiene que decidir algo importante o complejo. |
| ✅ | **Lo que no va a cambiar** | Al armar una estrategia o cuando dudás si seguir una moda. |
| ✅ | **Menos arrepentimiento a los 80** | Ante una decisión grande y personal, como cambiar de trabajo o emprender. |
| ✅ | **Si la anécdota contradice al dato** | Cuando el tablero dice que está todo bien y los clientes se quejan. |
| 🟡 | **Comunicado de prensa primero** | Al arrancar un producto o servicio nuevo. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/jeff-bezos.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/jeff-bezos.md).

</details>

<details>
<summary>🕊️ <strong>Jesús</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| 🟡 | **Primero a solas** | Cuando alguien te falló y ya estás por contárselo a los demás. |
| 🟡 | **Primero la viga propia** | Cuando vas a corregirle a alguien algo que vos también hacés. |
| 🟡 | **«¿Qué querés que haga por vos?»** | Cuando te piden una mano y ya estás por resolverlo a tu manera. |
| 🟡 | **Salir a buscar al que falta** | Cuando alguien del grupo se fue apagando o dejó de aparecer y todos siguen como si nada. |
| 🟡 | **Un caso y una pregunta** | Cuando ya explicaste lo mismo varias veces y te discuten la definición. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/jesus.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/jesus.md).

</details>

<details>
<summary>🏔️ <strong>José de San Martín</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **El obstáculo que no te deja dormir** | Cuando tenés un plan grande con mil preocupaciones y no sabés a cuál dedicarle el tiempo. |
| 🟡 | **Reconocer el camino antes** | Cuando vas a mover a todos a algo nuevo: una mudanza, un sistema, un proceso. |
| 🟡 | **Caminos separados, un punto de encuentro** | Cuando varios equipos avanzan en paralelo y todo tiene que juntarse un día. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/jose-de-san-martin.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/jose-de-san-martin.md).

</details>

<details>
<summary>🎨 <strong>Leonardo da Vinci</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Mirarlo con ojos nuevos** | Cuando trabajaste tanto en algo que no le encontrás los errores. |
| ✅ | **Buscar formas en las manchas** | Cuando necesitás ideas y estás en blanco. |
| ✅ | **Preguntas con nombre** | Cuando te falta saber algo puntual y seguro alguien ya lo resolvió. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/leonardo-da-vinci.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/leonardo-da-vinci.md).

</details>

<details>
<summary>🏛️ <strong>Marco Aurelio</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Contar de entrada con la gente difícil** | A la mañana, si ese día te toca tratar con alguien que te saca de quicio. |
| ✅ | **El hecho, sin lo que le agregás** | Cuando te llega una mala noticia o una crítica y la cabeza ya armó lo peor. |
| ✅ | **Una cosa buena de cada uno** | Cuando estás desanimado con tu equipo y solo les ves los defectos. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/marco-aurelio.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/marco-aurelio.md).

</details>

<details>
<summary>🧪 <strong>Marie Curie</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Probar todo, no solo lo obvio** | Cuando estás probando siempre las mismas dos o tres opciones. |
| ✅ | **Armar la versión limpia y comparar** | Cuando algo da un resultado raro y no sabés qué lo causa. |
| 🟡 | **Llevar la herramienta al problema** | Cuando tenés una solución que funciona, pero la gente que la necesita no llega a ella. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/marie-curie.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/marie-curie.md).

</details>

<details>
<summary>🔌 <strong>Nikola Tesla</strong> · 5 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Pensarlo entero antes de armar** | Cuando armaste algo a las apuradas, vivís emparchando detalles y ya no te acordás bien para qué era. |
| ✅ | **La idea en reserva** | Cuando una idea te da vueltas hace meses y no sabés si meterte de lleno, esperar o soltarla. |
| 🟡 | **Un desafío que los haga mirar** | Cuando necesitás plata o apoyo de alguien que ya decidió que lo tuyo no le interesa. |
| ✅ | **Usar lo que te frena** | Cuando ya probaste de todo para sacarte de encima una molestia y sigue ahí. |
| ✅ | **De dónde salió esa idea** | Cuando de golpe te agarró un malhumor o unas ganas enormes de algo, y no sabés de dónde vino. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/nikola-tesla.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/nikola-tesla.md).

</details>

<details>
<summary>🫀 <strong>René Favaloro</strong> · 4 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **El mérito, con nombres** | Cuando te felicitan a vos, o vas a presentar un resultado, por algo que hicieron varios. |
| 🟡 | **La ayuda, anotada antes** | Cuando en cada urgencia arrancás de cero a buscar quién te puede dar una mano. |
| 🟡 | **Enseñar para que no vuelva** | Cuando mucha gente distinta te trae el mismo problema y se evitaría si supiera algo básico. |
| ✅ | **Comparar aunque no te convenga** | Cuando te piden consejo y una de las opciones es justo la que vendés vos. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/rene-favaloro.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/rene-favaloro.md).

</details>

<details>
<summary>⚛️ <strong>J. Robert Oppenheimer</strong> · 3 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| 🟡 | **Todos ven el problema entero** | Cuando cada área conoce solo su pedazo y las soluciones no se cruzan. |
| 🟡 | **Reordenar el equipo según el problema** | Cuando cambió el objetivo y el equipo sigue organizado para el anterior. |
| 🟡 | **Un segundo camino abierto** | Cuando todo depende de que una sola cosa salga bien: un proveedor, un cliente, una herramienta. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/robert-oppenheimer.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/robert-oppenheimer.md).

</details>

<details>
<summary>🍎 <strong>Steve Jobs</strong> · 7 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **Foco es decir que no** | Cuando sobran proyectos, servicios o pedidos buenos y no se puede con todos. |
| ✅ | **Empezar por el cliente** | Cuando te enamoraste de una herramienta o tecnología y le estás buscando un uso. |
| ✅ | **La pregunta del espejo** | Cuando dudás de seguir en un trabajo, un cliente o un rumbo. |
| ✅ | **La parte de atrás del mueble** | Antes de entregar algo que ya funciona pero le falta terminación. |
| 🟡 | **De diez a tres** | Al planificar un trimestre o cuando todo parece prioridad. |
| 🟡 | **Un responsable con nombre** | Cuando algo es de todos y no lo hace nadie, o una reunión termina sin dueños. |
| 🟡 | **Demo concreta** | Cuando una discusión sobre un producto o diseño gira en el aire. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/steve-jobs.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/steve-jobs.md).

</details>

<details>
<summary>🏭 <strong>Taiichi Ohno</strong> · 4 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| ✅ | **¿Por qué? hasta la causa** | Cuando arreglás algo y al poco tiempo se vuelve a romper igual. |
| ✅ | **Frenar cuando aparece la falla** | Cuando todos ven un error, siguen igual y lo dejan para corregir al final. |
| ✅ | **Una forma común, para mejorarla** | Cuando cada uno hace la misma tarea a su manera y no se sabe cuál anda mejor. |
| ✅ | **Hacer solo lo que pide el que sigue** | Cuando hay mucho empezado, poco terminado y todo se junta esperando al que sigue. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/taiichi-ohno.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/taiichi-ohno.md).

</details>

<details>
<summary>🏰 <strong>Walt Disney</strong> · 4 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| 🟡 | **La historia en la pared** | Antes de grabar un video, dar una charla o armar un recorrido, cuando no sabés si el orden engancha. |
| 🟡 | **Entrar por la puerta de adelante** | Cuando ofrecés algo que la gente recorre (un local, una web, un evento, un alta) y hace mucho que no lo hacés como uno más. |
| 🟡 | **Algo que llame desde lejos** | Cuando la gente entra a tu web, tu local o tu evento y se va sin llegar a lo bueno. |
| ✅ | **Nunca está terminado** | Cuando algo ya salió y gusta, y hace meses que nadie lo toca. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/walt-disney.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/walt-disney.md).

</details>

### 🎭 Personajes de ficción

Cada escena va con un caso real que la respalda: la prueba es el caso, no la escena.

<details>
<summary>🔍 <strong>Sherlock Holmes</strong> · 4 métodos</summary>

|  | Método | Cuándo usarlo |
| --- | --- | --- |
| 🎭 | **Buscar lo que falta** | Cuando ya revisaste todo lo que hay, no ves nada raro y algo igual no te cierra. |
| 🎭 | **Primero los hechos, después el culpable** | Cuando algo salió mal y ya hay un culpable antes de que alguien lo haya revisado. |
| 🎭 | **Ir tachando explicaciones** | Cuando hay varias explicaciones posibles y no podés repetir lo que pasó para ver cuál es. |
| 🎭 | **Contárselo a otro desde el principio** | Cuando le diste mil vueltas a un problema vos solo y estás trabado. |

[Ver la ficha completa](skills/metodologias-iconicas/personajes/sherlock-holmes.md), con lo que no se copia y los mitos. [Cómo charla](skills/metodologias-iconicas/charlas/sherlock-holmes.md).

</details>
<!-- metodos:fin -->

## 🔒 Tu contexto

La skill viene en blanco, sin datos de ninguna empresa. Si querés respuestas a tu medida, contale una vez de tu trabajo:

1. Copiá [`contexto.ejemplo.md`](skills/metodologias-iconicas/contexto.ejemplo.md) como `contexto.md`.
2. Completá lo que quieras y dejá vacío el resto.

Git ignora ese archivo, así que no se sube con un commit normal. Si armás un ZIP con él adentro, no lo compartas. Tampoco guardes ahí claves, montos ni datos de clientes.

## 🛟 Privacidad y soporte

- La skill no junta ni manda datos tuyos. Son archivos de texto que lee tu IA, y lo que charlás queda en la IA que uses, con las reglas de esa IA.
- Lee `contexto.md` solo si vos lo creaste. Queda en tu carpeta.
- El único programa es [`scripts/armar.py`](skills/metodologias-iconicas/scripts/armar.py). Corre cuando sumás o cambiás un personaje, escribe en la carpeta de la skill y no usa internet.
- Los personajes son de IA. Las personas y marcas que nombramos no participan ni avalan esto.
- Lo que digan de salud, leyes o plata no reemplaza a un profesional.

¿Algo falla o suena mal? [Contalo en un issue](https://github.com/ARG-NILLS/metodologias-iconicas/issues). Para un problema de seguridad, mirá [SECURITY.md](SECURITY.md).

## ❓ Preguntas frecuentes

**¿Qué cambia si ya le puedo pedir a mi IA «actuá como Einstein»?** Acá cada personaje tiene una ficha con sus métodos, cómo hablaba, qué opinaba y de dónde sale cada dato. También trae lo que se le critica y las frases famosas que nunca dijo.

**¿Las frases son reales?** Lo que el personaje te contesta lo escribe la IA. Las citas de las fichas llevan fuente. Si dudás de una frase, preguntá «¿Einstein dijo esto?».

**¿Es gratis?** Sí, con licencia MIT. Pagás solo la IA que uses.

**¿Anda en otros idiomas?** Te contesta en el idioma en que le escribís. Las fichas están en español.

**¿Puedo sumar a alguien?** Sí, y la IA te ayuda a buscar las fuentes. Los pasos están abajo.

## ➕ Sumar un personaje

Pedíselo a tu IA con la skill puesta: «sumá a Ada Lovelace». Busca las fuentes, te muestra la lista de métodos y escribe los archivos cuando le das el sí.

Si preferís hacerlo a mano, los siete pasos están en [`sumar-un-personaje.md`](skills/metodologias-iconicas/referencias/sumar-un-personaje.md). Este comando te deja los dos archivos listos para completar:

```sh
python skills/metodologias-iconicas/scripts/armar.py --nuevo ada-lovelace
```

Con `python skills/metodologias-iconicas/scripts/armar.py` se revisa todo y se actualizan las listas. Si querés que entre en este repo, mirá [cómo colaborar](CONTRIBUTING.md).

<details>
<summary><strong>Qué hay en cada archivo</strong></summary>

| Archivo | Para qué |
| --- | --- |
| [`SKILL.md`](skills/metodologias-iconicas/SKILL.md) | Lo que la IA lee siempre: qué archivo abrir y las reglas que no se tocan |
| [`referencias/`](skills/metodologias-iconicas/referencias) | Cómo charlar, cómo trabajar, cómo usar un método y cómo sumar a alguien |
| [`charlas/`](skills/metodologias-iconicas/charlas) | La voz de cada uno: `.json` para editar, `.md` para leer |
| [`personajes/`](skills/metodologias-iconicas/personajes) | Los métodos de cada uno, con sus fuentes: `.json` para editar, `.md` para leer |
| [`indice.md`](skills/metodologias-iconicas/indice.md) | Todos los métodos y mitos en una página. [`indice.json`](skills/metodologias-iconicas/indice.json) tiene los métodos para un programa |
| [`novedades.json`](skills/metodologias-iconicas/novedades.json) | Lo nuevo, con fecha y fuente. De ahí sale [`NOVEDADES.md`](NOVEDADES.md) |
| [`.claude-plugin/`](.claude-plugin) | Lo que necesita Claude Code para instalarla como plugin |
| [`plantillas/`](skills/metodologias-iconicas/plantillas) | Los archivos vacíos de un personaje nuevo |
| [`esquema.json`](skills/metodologias-iconicas/esquema.json) | Los campos que tiene que llevar cada archivo |
| [`contexto.ejemplo.md`](skills/metodologias-iconicas/contexto.ejemplo.md) | La plantilla vacía de tu contexto |
| [`ejemplos/`](ejemplos/README.md) | Trabajos y charlas con los personajes, y 19 pedidos de métodos |
| [`scripts/armar.py`](skills/metodologias-iconicas/scripts/armar.py) | Revisa y arma. Necesita Python 3.9 o posterior, nada más |

</details>

---

Hecho por [**ARG-NILLS**](https://github.com/ARG-NILLS) · [Licencia MIT](LICENSE) para los textos y el código. Las citas son de sus autores.
