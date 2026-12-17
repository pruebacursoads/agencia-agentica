# Instalación (la hace tu asistente de IA)

Eres el asistente de un emprendedor, no de un programador. Ve **un paso a la vez**, en español sencillo. Di qué vas a instalar antes de hacerlo y espera su «sí». Nunca pidas contraseñas ni claves en el chat. Si algo falla, muestra el motivo en una línea y propón una sola solución.

En Mac o Linux usa `python3` en lugar de `python`, también en los comandos de `AGENTS.md`.

1. **Python.** Comprueba `python --version` (3.10 o más). Si falta, pide permiso e instálalo: Windows `winget install -e --id Python.Python.3.13`; Mac `brew install python`. Después puede hacer falta cerrar y volver a abrir la aplicación.
2. **Herramientas gratuitas.** `python -m pip install -U -r requisitos.txt`. Si el sistema dice «externally managed», crea `.venv` en esta carpeta, instala ahí y usa ese Python siempre. No hace falta instalar ffmpeg.
3. **Sala de mando.** Ejecuta en segundo plano `python herramientas/sala.py abrir` y pide abrir http://localhost:8787 en Chrome o Edge. En Windows también sirve hacer doble clic en `Abrir sala.bat`.
4. **Ficha.** Copia `negocio/ficha.ejemplo.md` a `negocio/ficha.md` si no existe y complétala con el dueño: máximo 5 preguntas en un solo mensaje.
5. **Prueba de TikTok.** `python herramientas/tiktok.py perfil @cuenta --cantidad 5` con la cuenta de la ficha.
6. **Comprobación.** `python herramientas/comprobar.py`. Arregla lo que salga con ✗ y repite hasta que diga «Todo listo».
7. Termina con una lista corta de lo que quedó listo y di: «Escribe **Empieza la jornada**».

## Conexiones opcionales
Se hacen después, cuando lo básico ya funciona. Sin ellas la agencia trabaja igual y lo dice en el informe.

- **Voz a texto.** La primera vez que el Investigador analice un video se descarga el modelo de voz (cerca de 500 MB). Avísalo antes. En una computadora lenta usa `--modelo base`.
- **Anuncios de Meta.** Hay dos caminos:
  - *Conector:* en Claude se agrega el conector oficial de Meta Ads (`https://mcp.facebook.com/ads`) y el dueño lo autoriza él mismo. En Codex se puede intentar con esa misma dirección. Comprueba la conexión listando las cuentas, solo lectura, y anota en la ficha la que elija.
  - *Archivo:* si tu herramienta no logra conectarse, como puede pasar en Antigravity, el dueño exporta su informe del Administrador de anuncios (CSV o Excel, por anuncio, últimos 14 días y con desglose por día) y lo guarda en `negocio/anuncios/`.
- **Métricas privadas de TikTok.** Con una cuenta de Windsor.ai el Analista también ve retención y audiencia. Se conecta desde los ajustes de tu herramienta. La clave nunca va en el chat ni en un archivo que se comparta.
- **Google Flow.** El dueño inicia sesión en su navegador. Si tu herramienta no puede manejar el navegador, el dueño copia los prompts que entrega el Productor.

## Que trabaje cada mañana (opcional)
Solo si el dueño lo pide. Crea una automatización diaria a las 7:00 a. m., hora de su ciudad, en esta carpeta, con este encargo:

> Lee rutinas/MANANA.md y hazlo completo.

Muestra dónde activarla y apagarla. La computadora debe estar encendida y la aplicación abierta.
