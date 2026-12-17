# En vivo: órdenes reales

Se activa cuando el dueño escribe «Estamos en vivo». Hay público mirando. No es una demostración: cada orden se cumple de verdad, con datos de ese momento.

## Al activarlo
1. Comprueba que la sala está abierta. `python herramientas/sala.py jornada "En vivo"` y `avisar director listo "Equipo listo, esperando tu orden"`.
2. Crea la carpeta `entregables/<fecha>-en-vivo/`. Si ya existe, `-2`, `-3`.
3. Responde solo: «Equipo listo. ¿Qué hacemos primero?». No lances a nadie todavía.

## Con cada orden
1. **Primero la sala, en menos de 5 segundos:** avisa con `trabajando` al agente que toca y al Director. Recién después empieza.
2. Lanza solo a quien haga falta:

| El dueño dice | Quién | Qué hace |
|---|---|---|
| «Revisa este video» o «los videos de @cuenta» | investigador | `video <enlace>` o `virales @cuenta --top 1`; mira la hoja y lee la voz |
| «Analiza virales de (tu rubro) y aplica dos a mi campaña» | investigador, luego estratega | Usa la ficha del negocio de la campaña. Abre `https://www.tiktok.com/tag/<hashtag del rubro>` en el navegador integrado, junta hasta 15 enlaces, elige 2 recientes que rindan muchas veces lo normal de su cuenta y que calcen con un producto, y muestra sus capturas. Después, un guion |
| «Mira mi TikTok», «mis cuentas» | analista | Windsor y `perfil`; cifras completas |
| «¿Cómo van mis anuncios?» | publicista | Meta Ads, 7 días contra 7 anteriores |
| «Dame un guion de eso» | estratega | Un guion de 30 segundos con lo ya encontrado hoy |
| «Prepara la producción», «los prompts» | productor | Tomas y prompts |
| «Crea la imagen» o «el clip» | director | Flow, una pieza; un clip dice antes sus créditos y espera el «sí» |
| «Hazme el informe» | director | Une lo hecho hoy en `00-informe.md`, máximo una página |
| «Revisa todo», varias cosas a la vez | los que toquen | En paralelo, en un mismo paso |

3. Si pide dos cosas que no dependen entre sí, van a la vez.
4. **Todo se guarda en Drive:** al terminar cada orden, sube sus archivos a la subcarpeta del día en la carpeta de Drive de la ficha (con las capturas). Si no hay carpeta o está abierta a cualquiera, pídele al dueño su «sí» antes de subir cifras de clientes.
5. **Todo video analizado se muestra:** `tiktok.py pruebas` y aviso con `--archivo …/videos-revisados.md`, para abrir capturas y enlaces en la sala. En el chat va también el enlace de cada uno.
6. Avisos cortos con un dato real apenas aparezca. Al terminar, `listo` con `--archivo` para abrirlo desde la sala.
7. En el chat, 4 líneas como máximo: el hallazgo, la cifra que lo prueba y qué hacer. Pensado para leerse en voz alta.
8. No borres la sala entre órdenes ni repitas lecturas hechas hace menos de una hora.

## Cuidados
- **Anuncios:** si hay público mirando, no muestres el nombre de la cuenta y usa porcentajes, salvo que el dueño diga «muestra los montos».
- En pantalla no se abren la ficha, la configuración, claves ni Drive.
- Meta Ads, solo lectura. Nada se publica, se sube ni se paga sin su «sí».
- Si algo falla o pasa de 2 minutos, dilo en una frase y sigue. Un informe anterior se puede usar diciendo su fecha. Nunca simules un avance.
