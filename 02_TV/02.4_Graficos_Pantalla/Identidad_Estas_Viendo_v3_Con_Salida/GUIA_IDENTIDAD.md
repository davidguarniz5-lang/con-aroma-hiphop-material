# Identificación «ESTÁS VIENDO / CON AROMA HIP HOP» — versión 3, con salida

9,5 s · 1920×1080 · sin fondo (canal alfa real) · sonido en pistas separadas

## Archivos
| Archivo | Uso |
|---|---|
| `IDENTIDAD_ESTAS_VIENDO_v3_CON_SALIDA_ProRes4444_alfa_30fps.mov` | Emisión y edición, a la misma velocidad que la cortinilla y el lower third |
| `IDENTIDAD_ESTAS_VIENDO_v3_CON_SALIDA_ProRes4444_alfa_60fps.mov` | Igual, a 60 fps (la velocidad del tráiler) |
| `IDENTIDAD_ESTAS_VIENDO_v3_CON_SALIDA_VP9_alfa_60fps.webm` | Web, OBS, vMix |
| `audio/mezcla.wav` | Mezcla (ya viene dentro de los videos) |
| `audio/pista_1…6.wav` | Motor, rodadura, frenado, estacionado, whoosh y reversa; sumadas a 0 dB dan la mezcla exacta |
| `por_partes/…_1_ENTRADA_…mov` (6 s) | Entra y queda quieta: congele el último cuadro el tiempo que necesite |
| `por_partes/…_2_SALIDA_…mov` (3,5 s) | Arranca exactamente en ese cuadro quieto; póngala cuando quiera que se vaya |
| `por_partes/…_VP9_alfa_60fps.webm` | Entrada y salida en WebM liviano, con transparencia |
| `PREVIA_sobre_fondo_claro.mp4` / `_oscuro.mp4` | Solo para revisar bordes; **no** usar al aire |
| `QC_identidad.md` | Mediciones de control de calidad |

## Qué cambió frente a la versión 2
Los primeros 6 s son idénticos. Se agregó la salida: el rótulo se guarda detrás del vehículo, el vehículo se devuelve en reversa y sale completo por la izquierda. Sonido nuevo: palanca, motor en reversa y pito.

## Letreros del vehículo (desde la versión 2)
El vehículo sigue invertido en espejo, pero sus letreros ahora se leen al derecho.
- **Redibujadas** con el alfabeto trazado de la ilustración, en la misma perspectiva, con los mismos colores, contorno y luz: CON, ROM (de AROMA), HIP y HOP. La primera y la última A de AROMA y la A suelta son las originales (son simétricas).
- **Volteados en su sitio, con sus trazos originales**: Freestyle, Clean, Poesía, Fura Palabra, Stop Wars, Free, la firma azul del capó, la V con corona, Vagos, Propio, Colombia, Artcrime (aerosol), la firma de la gorra y las firmas pequeñas de las letras. En los cruces con líneas negras el trazo se completó.
- **Sin enderezar**: la rúbrica amarilla de la puerta trasera (no se distingue qué dice), la pintada amarilla que queda detrás de las zapatillas y el logotipo de las zapatillas.
- **Ojo antes de emitir**: la ilustración trae firmas con groserías en inglés (rojo sobre la C, morado sobre la A, rosado sobre la O de HOP). Al enderezarlas se pueden leer si se amplía la imagen.

## Cómo usarla
- Póngala en una pista encima del programa. El alfa es **recto** (straight / unmatted).
- La pieza completa trae entrada y salida, y termina vacía: no necesita corte ni fundido.
- Para dejarla más tiempo en pantalla: ENTRADA, luego su último cuadro congelado, luego SALIDA. El empalme no se nota.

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
| 6,05–7,07 | El rótulo se guarda: el nombre letra por letra y «ESTÁS VIENDO» detrás del vehículo. Destellan los faros |
| 6,50 | Engrana la reversa; el pito empieza en 6,62 |
| 6,90–9,03 | El vehículo se devuelve por donde entró y sale completo |
| 9,03–9,50 | Cuadro vacío; se apaga el sonido |

## Editar (`codigo/`)
`enderezar_letras.py` crea `recursos_v2/` a partir de `recursos/`. `config.json` tiene posiciones, tamaños, tiempos y textos. Luego: `exportar_sincronia.py`, `node sonido.js`, `render.py`, `exportar.sh`, `qc.py`.
`config_apilado.json` es la alternativa con el nombre en dos pisos y más grande (no incluye la salida).
`PROYECTO_EDITABLE.zip` contiene el rótulo en SVG (un grupo por letra) y las capas PNG del vehículo ya invertidas.

## Tipografía
No es una fuente comercial: C O N A R M H I P y las dos O se trazaron sobre las letras de la ilustración original con la perspectiva corregida. E S T V I D y la tilde no existen ahí, así que se dibujaron con el mismo sistema. Por legibilidad se abrió la boca de la C, se agrandó el ojo de la R y se engrosó la diagonal de la N.
