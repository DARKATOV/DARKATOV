# Plan de Instagram · @ato_labs

Diseño = atoperez.dev / Ato Labs: fondo tinta `#0e0e10`, rojo `#d7141f`, gris `#9a9aa3`, Montserrat 800 (títulos) + Inter (texto), cuadrícula sutil, logo circular. Formato: carrusel 1080×1350 (4:5). Solo posts, sin vídeo.

## 1. Perfil (hazlo tú en la app; yo no tengo acceso a tu sesión de Instagram)

**Nombre (campo "Nombre", se busca por él):** `Ato Labs · IA y software`

**Bio (≤150 caracteres):**
```
IA, software y automatización explicados claro 🧪
Consultoría IT · Apps, APIs y bots
Galicia 🇪🇸 · ES/EN
```
**Enlaces (hasta 5):** atolabsofficial.com · atoperez.dev (portfolio + laboratorio de IA)

**Foto:** el logo circular (`img/logoAtoLabs.png`, recortado en `instagram/render/logo.png`).

**Ajustes recomendados**
1. Cambiar a **cuenta profesional** (Creador o Empresa) → da estadísticas y permite programar gratis desde Meta Business Suite.
2. Categoría: *Consultor de informática* (o "Servicios de TI"). Botón de contacto: tu email profesional.
3. Verificación en 2 pasos activada (app autenticadora, no SMS).
4. Texto alternativo en cada imagen (Ajustes avanzados al publicar) y activar sugerencias de cuenta similares.
5. Destacados (con portada roja/negra del mismo estilo): **Servicios · Proyectos · IA · Lab**.
6. Primer post fijado: "Qué es Ato Labs y qué vas a encontrar aquí".
7. Archivar (no borrar) lo antiguo que no encaje con la nueva línea.

## 2. Línea editorial

Promesa: *"Lo que importa de IA y tecnología, sin ruido."* Tono: directo, claro, en español, sin humo ni "Exciting news".

| Pilar | Qué es | Frecuencia |
|---|---|---|
| **Lo que importa esta semana** | 3–4 noticias de IA/tech con "por qué importa" y fuente | Lunes |
| **IA explicada** | Un concepto en 5 diapositivas (agente, RAG, contexto, tokens…) | Miércoles |
| **Lab / Proyectos** | Algo que construyo: proyecto de atoperez.dev, tip de código, automatización (Make/n8n), Flutter, NestJS | Viernes |

3 posts/semana. Domingo: 15 min para revisar y programar la semana. Sumar historias solo si hay tiempo (reposteo del post).

## 3. Calendario (4 semanas desde 2026-12-07)

| Fecha | Pilar | Tema |
|---|---|---|
| Mié 09/12 | IA explicada | Chatbot vs agente de IA ✅ *(hecho: `posts/2026-12-09-…`)* |
| Vie 11/12 | Lab | Presentación: qué es Ato Labs + qué vas a ver aquí (post fijado) |
| Lun 14/12 | Noticias | Resumen semanal (rutina automática) |
| Mié 16/12 | IA explicada | Qué es un token y por qué importa el coste |
| Vie 18/12 | Lab | El laboratorio de IA de atoperez.dev: 6 proveedores en un chat |
| Lun 21/12 | Noticias | Resumen semanal |
| Mié 23/12 | IA explicada | Qué es RAG (dar memoria a una IA) |
| Vie 25/12 | Lab | Pausa navideña: balance 2026 en 5 aprendizajes |
| Lun 28/12 | Noticias | Resumen del año en IA (lo que realmente cambió) |
| Mié 30/12 | IA explicada | Prompting: 4 reglas que funcionan de verdad |
| Vie 01/01 | Lab | Qué construyo en 2027 |
| Lun 04/01 | Noticias | Resumen semanal |

Las noticias **no se escriben por adelantado**: las trae la rutina cada semana con fuente. Nada de datos, cifras o fechas sin enlace verificable.

## 4. Rutina semanal automática

Cada **sábado por la mañana** una tarea programada: busca en la web las noticias de IA/tech de la semana (fuentes primarias: blogs oficiales, papers, prensa fiable), elige 3–4, escribe el carrusel de noticias + los posts de IA explicada y Lab de la semana siguiente, genera las imágenes con `render/render.py` y lo deja en `instagram/posts/<fecha>-<tema>/` (slides PNG + `caption.txt`) en la rama `claude/tender-gauss-w0bcwk`.

**Tu parte (≈15 min el domingo):** revisar, descargar los PNG, y en Meta Business Suite → *Crear publicación* → programar fecha/hora (recomendado 19:00 hora de España; ajusta con las estadísticas a las 3 semanas).

> Limitación real: Instagram no permite publicar automáticamente desde fuera sin una app de Meta aprobada (Graph API + cuenta profesional + app en revisión). Por eso la rutina prepara todo y tú pulsas "programar". Si más adelante quieres publicación 100 % automática, se puede montar con Make/n8n + Graph API.

## 5. Reglas de contenido
- Gancho en la primera línea; un beneficio concreto; un solo CTA ("guarda", "comparte", "¿tú qué harías?").
- 3–5 hashtags máximo: `#InteligenciaArtificial #Tecnologia #AtoLabs` + 1–2 del tema.
- Noticias: siempre fuente en la diapositiva y en el pie; si no se puede verificar, no entra.
- Responder comentarios en las primeras 2 h; seguir y comentar 5 cuentas del sector al día (10 min).
- Medir a las 4 semanas: guardados y compartidos pesan más que likes.

## 6. Cómo generar un post
```bash
pip install playwright   # una vez
CHROMIUM_PATH=/opt/pw-browsers/chromium python3 instagram/render/render.py instagram/posts/<post>.json
```
Formato del JSON: ver `posts/2026-12-09-que-es-un-agente-de-ia.json` (tipos de diapositiva: `cover`, normal con `text`/`points`/`source`, `cta`).
