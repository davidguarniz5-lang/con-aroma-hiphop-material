# QC — Identificación «Estás viendo Con Aroma Hip Hop»

| Punto | Medición | Estado |
|---|---|---|
| Archivo ProRes 4444 a 60 fps | 1920x1080, 60/1, 9.50 s, yuva444p12le, audio pcm_s24le 48000 Hz | OK |
| Archivo ProRes 4444 a 30 fps | 1920x1080, 30/1, 9.50 s, yuva444p12le, audio pcm_s24le 48000 Hz | OK |
| Alfa real dentro del MOV | 570 cuadros; alfa leído del MOV frente al render, a resolución completa en 30 cuadros: diferencia máx. 0.0012 | OK |
| Empieza vacío | alfa máx. del cuadro 0: 0.000 | OK |
| Sin fondo en ningún cuadro | mínimo de cuadro 100 % transparente en los 570 cuadros: 72.6 %; alfa máx. sobre el vehículo (y<380): 0.0000 | OK |
| Entra desde fuera por la izquierda | aparece en el cuadro 3 por las columnas 0–5 | OK |
| Letreros del vehículo al derecho | «CON» coincide 0.79 (al revés 0.11); «ROM» coincide 0.82 (al revés 0.28); «HIP» coincide 0.86 (al revés -0.29); «HOP» coincide 0.86 (al revés -0.37) — en AROMA la primera y la última A son las originales | OK |
| Resto del vehículo: espejo exacto del original | último cuadro de la entrada frente a la ilustración original volteada (escala uniforme 0.3289; fuera de los letreros enderezados y de las tapas de rueda, que giraron): correlación 0.9956, diferencia media 2.7/255; frente a la original sin voltear: 0.18 | OK |
| Desacelera y estaciona | velocidad 367 → 144 (2 s) → 0 px/s a los 3.25 s; nunca retrocede; posición final x=52 | OK |
| Ruedas giran sin patinar | giro × radio = avance (error máx. 5.7e-14 px); vueltas de la delantera 1.26 | OK |
| Texto | «ESTÁS VIENDO» / «CON AROMA HIP HOP»; letras dibujadas ESTÁSVIENDO CONAROMAHIPHOP | OK |
| Texto y vehículo no se tapan; márgenes | vehículo hasta x=649, texto x 692–1812 (margen seguro de título: 96–1824) | OK |
| Entrada termina quieta | cambio máximo entre cuadros en los últimos 0,2 s: 0.0/255 | OK |
| Tiempo de lectura | texto completo desde 3.68 s: 2.32 s de lectura | OK |
| Sonido en pistas independientes | 6 pistas cuya suma es la mezcla (error máx. 4.8e-07); pico -3.5 dBFS | OK |
| Empalme entrada → salida | cambio entre el último cuadro de la entrada y el primero de la salida: 0.0/255 | OK |
| Sale completo, sin corte | retrocede sin volver hacia adelante; vacío desde 9.03 s hasta el final (0.47 s para la cola del sonido); alfa del último cuadro 0.000; cambio máx. de paso 0.15 px/cuadro | OK |
| El texto se guarda antes de arrancar | última letra visible en 7.05 s, ya tapada por el vehículo (alfa que el texto suma a la derecha del vehículo: 0.000; a la izquierda: 0.000); el vehículo solo ha retrocedido 1 px | OK |
| Sonido de reversa | 3 pitos de reversa a pleno volumen (los demás se apagan mientras el vehículo se aleja) entre 6.62 y 7.82 s; silencio al final: -138 dBFS | OK |
