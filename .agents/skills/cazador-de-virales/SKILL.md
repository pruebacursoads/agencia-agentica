---
name: cazador-de-virales
description: Método para encontrar videos de TikTok que rinden muy por encima de lo normal, analizarlos (gancho, estructura, texto, señales) y convertirlos en estructuras propias sin copiar. Úsala para competidores, referentes, nichos, hashtags, tendencias o scraping de TikTok.
---
# Cazador de virales

**Idea central:** «viral» no es tener muchas vistas, es rendir muchas veces lo normal *de esa cuenta*. Un video con 30,000 vistas en una cuenta que suele tener 3,000 enseña más que uno con 100,000 en una cuenta de un millón.

## 1. Encontrar
**Por cuentas (lo más confiable)**
```
python herramientas/tiktok.py virales @cuenta1 @cuenta2 --top 3 --dias 120
```
**Por nicho.** TikTok no deja leer hashtags con la herramienta, pero sí se ven en el navegador:
1. Abre en el navegador `https://www.tiktok.com/tag/<hashtag>`, sin iniciar sesión. Si aparece una verificación (captcha), detente y trabaja por cuentas.
2. Copia los enlaces `https://www.tiktok.com/@…/video/…` visibles, hasta 30, en `datos/enlaces.txt`, uno por línea.
3. Ejecuta `python herramientas/tiktok.py enlaces datos/enlaces.txt --top 3`.
4. Aquí no se conoce lo normal de cada cuenta. Antes de llamar viral a uno, comprueba su cuenta con `perfil`.

## 2. Analizar cada video
Mira `datos/tiktok/<id>/hoja.jpg` y lee `ficha.json`. Completa:

| Campo | Qué anotar |
|---|---|
| Señal | Vistas, veces lo normal, interacción y guardados, con la fecha de lectura |
| Gancho 0–3 s | Qué se ve, qué se dice y qué texto aparece |
| Tipo de gancho | Pregunta, cifra, error, comparación, secreto, resultado primero o situación divertida |
| Por qué detiene | Curiosidad, miedo a perder, identificación, sorpresa o utilidad |
| Estructura | Los bloques con sus segundos |
| Ritmo | Cambios de plano y de ubicación |
| Texto y hashtags | Promesa en menos de 10 palabras; cantidad y mezcla |
| Acción | Qué le pide al público |
| Comentarios probables | Qué pregunta deja abierta |

Separa lo que **viste** de lo que **supones**. Nadie de afuera sabe con certeza por qué un video explotó.

**Deja siempre la prueba.** `python herramientas/tiktok.py pruebas <enlace1> <enlace2> --carpeta entregables/<fecha>` crea una página con las capturas, el enlace y las cifras de cada video. Se abre desde la sala.

## 3. Convertir en estructura propia
Escribe la fórmula sin sus frases ni su tema:
> «[Situación cotidiana] → [el equipo responde] → [problema inesperado] → [decisión del dueño]»

Luego prueba que sirve para el negocio de la ficha con un ejemplo de una línea.

## Límites
- Solo contenido público. Hasta 5 cuentas y 30 enlaces por jornada.
- No iniciar sesión, no saltar verificaciones y no descargar en masa.
- El video se borra después del análisis; quedan los cuadros, el texto y los datos.
- No volver a publicar videos ajenos, ni copiar guiones, voces o rostros.

## Si falla
1. Actualiza la herramienta: `python -m pip install -U "yt-dlp[default,curl-cffi]"`. TikTok cambia seguido; casi siempre es esto.
2. Espera 10 minutos y prueba con una sola cuenta.
3. Si una cuenta sigue sin abrir, puede ser privada o restringida. Cámbiala por otra.
