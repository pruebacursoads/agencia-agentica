---
name: flow-por-lotes
description: Genera lotes de imágenes y videos en Google Flow desde el navegador del dueño, los descarga ordenados y los pasa a edición, cuidando créditos y la cuenta. Úsala cuando haya un guion aprobado y toque producir en Flow.
---
# Flow por lotes

Escribe los prompts con `nanobanana2-image-prompts` y `omni-flash-prompts`. Esta skill cubre cómo ejecutarlos.

## Costos vistos en pantalla (plan gratis, 16-dic-2026)
| Qué | Créditos |
|---|---|
| Imagen con Nano Banana 2.1 | 0 |
| Video Omni 1.2 Flash, 720p | 3 por segundo (6 s = 18, 10 s = 30) |
| Video Omni 1.2 Flash, 360p, 10 s | 10 |

Son 50 créditos al día y se renuevan a la hora que muestra el menú de la cuenta. Flow enseña el costo antes de generar: **confírmalo siempre ahí**, puede cambiar.

## Antes de generar
1. El dueño aprobó el guion y el lote: cuántas piezas, qué dicen y cuántos créditos gastan.
2. Abre Flow en el navegador donde ya inició sesión. Nunca escribas su contraseña.
3. Mira los créditos disponibles. Si no alcanzan, reparte el lote en dos días.
4. Crea un proyecto por video, con nombre `AAAA-MM-DD tema`.

## El lote
1. **Imágenes primero**: escenas y personaje en 9:16. Elige con el dueño las que pasan.
2. **Videos después**, con esas imágenes como ingredientes. Si hay avatar, usa `@me`; si no existe, la foto del dueño como ingrediente.
   - Primero una imagen base: el dueño en su escena. Se reutiliza en todos los clips para que no cambien la cara, la ropa ni el lugar.
   - Frases de 14 a 16 palabras en 6 s y de 24 a 28 en 10 s. La cara habla a cámara desde el primer segundo.
   - Pide siempre «sin música, sin subtítulos, sin texto»: eso se agrega en la edición.
   - Con solo la foto, la voz es inventada. Para que sea la del dueño, él debe crear su avatar en Flow con un videoselfie.
   - Para una toma nueva, usa la imagen base como ingrediente. Si pones un clip anterior, Flow conserva la voz pero también copia sus gestos, su encuadre y su duración.
   - Si los créditos alcanzan, prueba en 360p antes de pagar 720p.
3. Genera **una pieza a la vez** (x1): envía, espera el resultado, revísalo y recién sigue.
4. Anota cada pieza en `entregables/<fecha>/lote.md`: número, prompt, ingredientes, créditos, estado y archivo.
5. Dos intentos por pieza como máximo. Si sigue mal, cambia la toma o grábenla con el celular.

## Cuidar la cuenta
«Lote» es la lista de piezas aprobadas. **Se generan en fila, nunca en paralelo.**

1. **Una pieza a la vez:** x1, una pestaña, un solo agente. La siguiente sale cuando la anterior terminó, se descargó y se revisó.
2. **Un video completo por día:** hasta 7 imágenes y 10 clips, en dos tandas: primero las imágenes y los clips con avatar; después, los de producto. Es un tope nuestro por prudencia: Google no publica el suyo. La primera vez en una cuenta, empieza con 1 clip y luego 5.
3. **Sin VPN.** Google pide apagarla si sale el aviso.
4. **Una sola cuenta**, la del dueño. Nada de cambiar de cuenta para seguir.
5. **No se disimula.** Nada de pausas al azar, clics falsos ni trucos para parecer una persona. Las condiciones de Google prohíben saltarse sus protecciones, y eso sí pone en riesgo la cuenta.

### Si aparece un aviso
| Aviso | Qué hacer |
|---|---|
| «Actividad inusual» | Detente y avisa en la sala con `problema`. Google indica esperar un par de minutos y apagar la VPN. Después el dueño hace **un** intento con su propio clic. Si vuelve a salir, se termina por hoy |
| «Estás generando demasiado rápido» | Detente y sigue otro día. Google baja el ritmo permitido tras muchas piezas en un día |
| Verificación o captcha | La resuelve el dueño, nunca el agente |
| Rechazo del contenido | Entiende la regla y cambia la idea. No la disfraces con otras palabras |

Si una generación falla, Google devuelve los créditos en una hora como máximo. Ninguna regla garantiza que el aviso no salga: hay usuarios que lo recibieron en su primer intento.

### Si hace falta volumen
Muchas piezas seguidas, o los clips de producto sin cara ni voz, pueden ir por el servicio de Google para programas (API de Gemini). Es de pago: unos US$ 0,07 por segundo de video en 720p y US$ 0,034 por imagen 1K con Nano Banana 2.1. No acepta audio de referencia, así que no sirve para la voz del avatar. Cada uso gasta dinero: pide el «sí» con el costo.

Solo el rostro y la voz del dueño o de quien haya dado permiso. Nunca los de un competidor.

Fuentes, leídas el 16-dic-2026: [ayuda de Flow](https://support.google.com/flow/answer/16353333?hl=en), [condiciones de Google](https://policies.google.com/terms), [precios de Gemini](https://ai.google.dev/gemini-api/docs/pricing).

## Descargar y editar
1. Descarga cada pieza aprobada y muévela a `entregables/<fecha>/tomas/` como `01-gancho.mp4`, `02-…`.
2. Comprueba que abre, su duración, el formato vertical y que la voz dice lo del guion.
3. Pasa a `fabrica-de-video` con el guion, el orden de tomas y el plan de edición.
4. Entrega un solo video final y bórrale los archivos intermedios.
5. Publicar es decisión del dueño.
