---
name: fv-marca
description: Entrevista de marca para el emprendedor. Define de forma conversada su logo, colores, tipografía, tono, nombre en pantalla, cierre (CTA) y estilo de subtítulos, pide referencias de ediciones que le gusten (videos o capturas) y las analiza, y guarda todo en estilo.json. Úsala la primera vez que alguien usa la Fábrica de Video, cuando quiera cambiar su estilo, o cuando diga "quiero que se vea como…".
---

# Marca del emprendedor

`<SKILLS>` = `.agents/skills`, dentro de la carpeta `agencia-agentica`. El resultado es `Mi estilo/estilo.json`, que lee el motor de edición.

Lee primero `Mi negocio/ficha.md` (la arma el director) y, si existe, `Mi negocio/adn-de-marca.md` (Fábrica de Marketing con IA): toma de ahí nombre, tono, llamado a la acción, logo, colores y tipografías, y pregunta solo lo que falte. Nunca uses la identidad de otra marca.

## Marca exprés (misión 1 · primer reel)
Para que el primer video salga pronto. **Solo 2 preguntas**, una por mensaje:
1. «¿Qué nombre o usuario quieres que aparezca en pantalla?»
2. «¿Tienes un color de marca o tu logo? Si me pasas el logo, saco los colores de ahí.»

Todo lo demás lo decides tú según la ficha: estilo base (`calido` para comida, belleza, familia y fe · `oscuro-pro` para tecnología, autos y servicios · `minimal-claro` para moda, inmobiliaria y salud), una tipografía de la lista que encaje con el tono, música `calma` baja, subtítulos de impacto en mayúsculas y el llamado a la acción de su ficha. Crea el estilo con `crear_estilo.py`, **no le muestres el archivo** y dile en una línea: «Usé tu nombre y tu color; tu marca completa la armamos después del primer video.» Si el contraste sale débil, corrígelo tú.

## Entrevista completa (misión 2)
Después del primer reel, o cuando el alumno quiera cambiar su estilo.

### Cómo conversar
Usa preguntas con opciones (máximo 4 por tanda, tu recomendación primero). No preguntes lo que ya sabes. Habla simple: nada de "tokens" ni "paleta cromática".

**Tanda 1 · Quién es**
1. ¿Cómo se llama tu marca o tu nombre en pantalla? ¿Tu usuario de redes?
2. ¿A quién le hablas y qué vendes o enseñas? (sirve para el tono)
3. ¿Cómo hablas? cercano · directo · elegante · divertido
4. ¿Tienes logo? (pásalo como PNG con fondo transparente) · no tengo (se usará tu nombre escrito)

**Tanda 2 · Cómo se ve**
5. **Referencias**: "Pásame 2 o 3 videos o capturas de cuentas que te gusten cómo se ven." Pídelos como archivos en `Mi estilo/referencias/`. No intentes descargar videos de redes: pide archivos o capturas.
6. Estilo de partida (muéstralos con una frase cada uno): `oscuro-pro` (fondo oscuro, moderno) · `calido` (tonos cálidos, redondeado) · `minimal-claro` (limpio, fondo claro) · `metodo-el-marketero` (amarillo y violeta, mayúsculas).
7. Colores: ¿tienes colores de marca? (códigos o "el naranja de mi logo"). Si no, propón desde las referencias.
8. Tipografía: ofrece 2-3 de la lista según el tono (Montserrat, Poppins, Inter, Outfit, Nunito, Playfair Display, Oswald, League Gothic, Archivo Black, EB Garamond, Lato, Roboto, Open Sans). **Solo esas**: el motor ya sabe cargarlas (se descargan solas la primera vez, con internet); una fuente de afuera exige agregar su archivo.

**Tanda 3 · Cómo cierra**
9. Llamado a la acción al final (ej. "ESCRÍBEME", "ÚNETE EN MI PERFIL") y una línea de apoyo.
10. Música: calma · energía · ninguna · tengo la mía. (En videos serios o con mucha voz, "ninguna" o "calma" bajita.)
11. ¿Subtítulos grandes de impacto o más discretos? ¿en mayúsculas?

## Analizar las referencias
```bash
python "<SKILLS>/fv-marca/scripts/analizar_referencias.py" "Mi estilo/referencias/ref1.png" "Mi estilo/referencias/ref2.mp4" --salida "Mi estilo/referencias.json"
```
Da la paleta dominante, una sugerencia (fondo, acento, texto) y los cortes por minuto de cada video. **Además, MIRA tú las imágenes o fotogramas** (extráelos con ffmpeg si son videos) y describe lo que no se mide: tipo de letra, dónde van los subtítulos, qué gráficos usan, ritmo. Resume al alumno en 3 líneas: "veo que te gusta X, Y, Z".

## Crear el archivo de estilo
```bash
python "<SKILLS>/fv-marca/scripts/crear_estilo.py" --preset oscuro-pro --nombre "Mi Marca" --handle @mimarca --fuente Poppins --acento "#FF8800" --secundario "#8B5CFF" --fondo "#07080F" --cta "ESCRÍBEME" --cta-sub "Link en mi perfil" --mood calma --logo "Mi estilo/logo.png" --salida "Mi estilo"
```
- `--listar` muestra estilos base y fuentes disponibles.
- Avisa si el **contraste** es débil (texto/acento sobre fondo) o si la fuente no está incluida. Corrige con el alumno, no en silencio.
- Genera también `Reglas-de-estilo.md` legible. Muéstraselo y pide su visto bueno.

## Reglas de diseño que siempre aplican (explícalas si preguntan)
Ningún texto menor de 28 px · un gráfico por idea · un hueco, un gráfico a la vez · nada tapa la cara · nada importante bajo y=1540 (botones de la red) · máximo 1 palabra clave de color por frase.

## Aprender con el tiempo
Cada vez que el alumno diga qué le gusta o qué no ("mis textos nunca arriba", "quiero más zoom"), agrégalo a `Reglas-de-estilo.md` y, si afecta a números (tamaño, posición), a `estilo.json`.

## Qué NO hacer
- No inventes un logo ni uses logos de terceros. Si no tiene, el nombre escrito en su tipografía es su marca.
- No copies el estilo de otra persona al pie de la letra; usa las referencias para inspirarte.
