# Identificación «ESTÁS VIENDO / CON AROMA HIP HOP» — versión 2, letras al derecho

6 s · 1920×1080 · sin fondo (canal alfa real) · sonido en pistas separadas

## Archivos
| Archivo | Uso |
|---|---|
| `IDENTIDAD_ESTAS_VIENDO_v2_LETRAS_AL_DERECHO_ProRes4444_alfa_30fps.mov` | Emisión y edición, a la misma velocidad que la cortinilla y el lower third |
| `IDENTIDAD_ESTAS_VIENDO_v2_LETRAS_AL_DERECHO_ProRes4444_alfa_60fps.mov` | Igual, a 60 fps (la velocidad del tráiler) |
| `IDENTIDAD_ESTAS_VIENDO_v2_LETRAS_AL_DERECHO_VP9_alfa_60fps.webm` | Web, OBS, vMix |
| `audio/mezcla.wav` | Mezcla (ya viene dentro de los videos) |
| `audio/pista_1…5.wav` | Motor, rodadura, frenado, estacionado y whoosh; sumadas a 0 dB dan la mezcla exacta |
| `PREVIA_sobre_fondo_claro.mp4` / `_oscuro.mp4` | Solo para revisar bordes; **no** usar al aire |
| `QC_identidad.md` | Mediciones de control de calidad |

## Qué cambió frente a la versión 1
El vehículo sigue invertido en espejo, pero sus letreros ahora se leen al derecho. Animación, tiempos, sonido y rótulo son los mismos.
- **Redibujadas** con el alfabeto trazado de la ilustración, en la misma perspectiva, con los mismos colores, contorno y luz: CON, ROM (de AROMA), HIP y HOP. La primera y la última A de AROMA y la A suelta son las originales (son simétricas).
- **Volteados en su sitio, con sus trazos originales**: Freestyle, Clean, Poesía, Fura Palabra, Stop Wars, Free, la firma azul del capó, la V con corona, Vagos, Propio, Colombia, Artcrime (aerosol), la firma de la gorra y las firmas pequeñas de las letras. En los cruces con líneas negras el trazo se completó.
- **Sin enderezar**: la rúbrica amarilla de la puerta trasera (no se distingue qué dice), la pintada amarilla que queda detrás de las zapatillas y el logotipo de las zapatillas.
- **Ojo antes de emitir**: la ilustración trae firmas con groserías en inglés (rojo sobre la C, morado sobre la A, rosado sobre la O de HOP). Al enderezarlas se pueden leer si se amplía la imagen.

## Cómo usarla
- Póngala en una pista encima del programa. El alfa es **recto** (straight / unmatted).
- Los últimos 0,2 s están totalmente quietos: para dejarla más tiempo, congele el último cuadro.
- No trae animación de salida (no estaba en el pedido): sáquela con corte o con un fundido.

## Tiempos
| Segundo | Qué pasa |
|---|---|
| 0,00–0,70 | El vehículo entra desde fuera, por la izquierda |
| 0,70–3,25 | Frena: baja el frente, la carga y las zapatillas se van hacia adelante |
| 1,72–2,72 | «ESTÁS VIENDO» sale de detrás del vehículo |
| 2,30–3,68 | «CON AROMA HIP HOP» se revela letra por letra |
| 3,25 | Estacionado: rebote de suspensión, destello de faros |
| 3,95–4,70 | Un brillo cruza el título |
| 4,60–6,00 | Todo se aquieta |

## Editar (`codigo/`)
`enderezar_letras.py` crea `recursos_v2/` a partir de `recursos/`. `config.json` tiene posiciones, tamaños, tiempos y textos. Luego: `exportar_sincronia.py`, `node sonido.js`, `render.py`, `exportar.sh`, `qc.py`.
`config_apilado.json` es la alternativa con el nombre en dos pisos y más grande (cópiela sobre `config.json`).
`PROYECTO_EDITABLE.zip` contiene el rótulo en SVG (un grupo por letra) y las capas PNG del vehículo ya invertidas.

## Tipografía
No es una fuente comercial: C O N A R M H I P y las dos O se trazaron sobre las letras de la ilustración original con la perspectiva corregida. E S T V I D y la tilde no existen ahí, así que se dibujaron con el mismo sistema. Por legibilidad se abrió la boca de la C, se agrandó el ojo de la R y se engrosó la diagonal de la N.
