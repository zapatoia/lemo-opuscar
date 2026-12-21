# Fact-check, capítulo 6 (Trabajo e ingresos)

Revisado el 21-12-2026. Método: unas 10 búsquedas web (resúmenes de BOE, AEAT, SEPE, La Moncloa, despachos y prensa especializada). Nota: en la primera pasada se agotó el cupo de búsquedas y la descarga directa de páginas (BOE, AEAT, SEPE) no funcionaba desde este entorno. Las afirmaciones anteriores a junio de 2026 se contrastaron además con normativa conocida (LIRPF, RIRPF, ET, LGSS, RDL 2/2023, RDL 2/2024, Ley 7/2024, Ley 28/2022). Los ejemplos se recalcularon en Python.

**Supuestos del recálculo del neto:** SS del 6,50 % hasta la base máxima (5.101,20 × 12); rendimiento neto previo = bruto − SS; reducción del art. 20 LIRPF (7.302 € hasta 14.852 €; −1,75 × exceso hasta 17.673,52 €; 2.364,34 − 1,14 × exceso hasta 19.747,50 €); 2.000 € de otros gastos; escala estatal 9,5/12/15/18,5/22,5/24,5 % más una escala autonómica igual a la estatal (la del algoritmo de retenciones, parecida a la de Castilla-La Mancha); mínimo personal de 5.550 € en las dos escalas; deducción SMI 2026 (590,89 € − 0,2 × (RI − 17.094)). Resultado: los cuatro ejemplos (20.000/30.000/45.000/60.000) coinciden con la tabla del autor, al euro.

| # | Afirmación | Veredicto | Fuente |
|---|---|---|---|
| 1 | Cotización del trabajador 6,50 % (4,70 + 1,55 + 0,10 + 0,15); temporal 6,55 % | OK | Orden PJC/297/2026; RDL 2/2023 (MEI) |
| 2 | Tipos de la empresa (23,60 / 5,50 / 6,70 / 0,60 / 0,75) | OK | Orden PJC/297/2026 (resúmenes de mutuas) |
| 3 | MEI 2027 del 1,00 % (0,83 + 0,17), "según el RDL 46/2026" | corregido (el calendario es del RDL 2/2023); se añade el 6,52 % de 2027 | RDL 2/2023; Garrigues, elderecho |
| 4 | Base máxima 2026: 5.101,20 € | OK | Orden PJC/297/2026; Garrigues, Wolters Kluwer |
| 5 | Base mínima 2026: 1.424,40 € ("grupo 7 y siguientes") | corregido (grupos 4 a 7; los grupos 8 a 11 cotizan por días); cifra OK | conversoriaecnae / laboral-social (RDL 46/2026) |
| 6 | Cuota de solidaridad 2026: 1,15 % en el primer tramo | OK; se añaden los tipos de 2027 (1,38/1,50/1,75 %) | RDL 2/2023; Garrigues, elderecho |
| 7 | Base máxima 2027 ≈ 5.340,90 € | suavizado ("unos 5.341 €", 3,5 % + 1,2 puntos; que.es da 5.342 €; pendiente de la orden de 2027) | elderecho, democrata, que.es (dic. 2026) |
| 8 | RDL 46/2026, BOE 16-12-2026, pendiente de convalidación | OK; precisado (Diputación Permanente prevista el 22-12) | laboral-social, tirant, conversoriaecnae |
| 9 | "Aprobado por un Gobierno en funciones" | eliminado (no verificado) | — |
| 10 | Escala de retención 19–47 %, mínimo personal 5.550 €, otros gastos 2.000 € | OK | LIRPF arts. 19, 57, 63, 74; algoritmo AEAT |
| 11 | Reducción por rendimientos del trabajo (7.302 / 14.852 / 19.747,50) | OK; se explica en el texto | LIRPF art. 20 |
| 12 | Deducción SMI 2026: 590,89 €, hasta 17.094 €, cero en 20.048,45 € | OK (coherente con la pendiente del 0,2; RDL 5/2026 según prensa) | AEAT; idealista; democrata |
| 13 | RDL 38/2026: 1.033,58 € hasta 18.004 €, cero en 23.171,89 € | OK; se añade que ya está convalidado (26-11-2026) y el límite de 6.500 € de otras rentas | AEAT 18-11-2026; CSIF; laboral-social |
| 14 | Retención voluntaria superior, hasta final de año | OK | RIRPF art. 88.5 |
| 15 | Retención mínima del 2 % en contratos de menos de un año | OK | RIRPF art. 86 |
| 16 | SMI 2026: 1.221 € / 17.094 € (RD 126/2026) | OK | BOE; fieldfisher |
| 17 | SMI 2027: 1.286 € / 18.004 €, +5,3 %, RD 1013/2026 (BOE 19-11-2026) | OK | BOE-A-2026-24189; Cuatrecasas; Pérez-Llorca; laboral-social |
| 18 | SMI diario 2025 ("—") | corregido (39,47 €) | cálculo, 1.184/30 |
| 19 | Tabla de neto 20.000–60.000 € | OK (recalculado); se precisan supuestos y la CCAA | python |
| 20 | Caso de 30.000 € (4.926 €, 16,4 %) | OK | python |
| 21 | Despido: 33 días/24 meses, 20 días/12 meses, 12 días fin temporal, 45/33 antes de 2012 con tope 720 días/42 mensualidades | OK | ET arts. 49, 53, 56; DT 11.ª |
| 22 | Indemnización exenta hasta 180.000 € | OK | LIRPF art. 7.e |
| 23 | Ejemplo de indemnización (13.562 € / 8.219 €) | OK | python |
| 24 | El TS dice que los jueces no pueden subir los 33 días | OK; se añade la fecha (STS 736/2025, 16-07-2025) | Pérez-Llorca, legaltoday, ara.cat |
| 25 | Mesa del Ministerio con sindicatos y patronal | eliminado (no verificado, irrelevante para decidir) | — |
| 26 | Paro: 360 días en 6 años, 70 %/60 %, 15 días hábiles, base de 180 días | OK | LGSS arts. 266, 268, 270 |
| 27 | Propuesta del 50 % desde el día 361 | eliminado (no verificado) | — |
| 28 | Topes 2026 (560/749 € y 1.225/1.400/1.575 €), IPREM de 600 € | OK | SEPE, "Cuantías anuales"; ineaf |
| 29 | Tabla de duración (120–720 días) | OK | LGSS art. 269 |
| 30 | Subsidio: 95/90/80 % del IPREM; mayores de 52, 80 %; rentas por debajo de 915,75 € | OK | RDL 2/2024; SEPE |
| 31 | CAE: hasta 180 días; 480 € y 360 € y "baja después" | corregido/completado (80/60/40/30/20 % del IPREM con jornada completa; los porcentajes dependen de la jornada) | SEPE (tabla reproducida por supercontable); La Moncloa |
| 32 | "El CAE no es para el paro contributivo" | suavizado (las fuentes de 2026 son contradictorias: "está pensado para los subsidios") | La Moncloa 2026; SEPE |
| 33 | Tabla RETA 2026 (15 tramos, 31,50 %, 205,88–607,35 €), tramos 9–11 incluidos | OK (bases de 2025 prorrogadas × 31,50 %) | Holded, UPTA, Umivale; cálculo |
| 34 | 2027: misma tabla de bases, 31,60 %, tramos 11–12 con la nueva base máxima | OK; se añaden las cuotas de 2027 (206,53–609,28 €) | elderecho, democrata, conversoriaecnae |
| 35 | Base mínima de los societarios: 1.424,40 € → 1.500,33 € | OK | conversoriaecnae; elderecho |
| 36 | Tarifa plana: 80 €, 88,64 € reales en 2026, se mantiene en 2027 | OK | Declarando, Holded; RDL 46/2026 art. 3.6 |
| 37 | Ejemplo de la diseñadora (≈ 2.567 €/mes → G7, 427 €) | OK | python |
| 38 | RDL 43/2026: gastos de difícil justificación del 10 % con un máximo de 3.000 € en 2026 | OK (pendiente de convalidación) | Tirant; elderecho; Cuatrecasas |
| 39 | "El 7 % corresponde solo a 2023" | suavizado ("ejercicios anteriores") | — |
| 40 | Módulos: reducción del 10 % en 2026 | OK (precisado: del 5 al 10 %, 15 % agrícolas) | Tirant; elderecho |
| 41 | Pago fraccionado del 19 % y exención del 130 desde 2027; IVA anual por debajo de 85.000 € | no verificable en detalle (citado en la nota de la AEAT, según el autor); se mantiene como pendiente | fiscal-impuestos (citado por el autor) |
| 42 | Verifactu aplazado al 6-10-2028 (RDL 43/2026); fechas previas de 2027 (RDL 15/2025) | OK; se avisa de que, si no se convalida, vuelven las fechas de 2027 | Cuatrecasas; Tirant; lookuptax |
| 43 | Factura electrónica B2B: "previsiblemente oct. 2027/2028; algunas guías dicen julio" | corregido: 6-10-2027 (más de 8 M€) y 6-10-2028 (resto); la orden se publicó en el BOE el 5-10-2026 | AEAT (novedades 2026); articulo14; finreg360 |
| 44 | Dietas del autónomo: 26,67/48,08 € y 53,34/91,35 € | OK | RIRPF art. 9; LIRPF art. 30.2.5.ª |
| 45 | Suministros al 30 % de la parte afecta; seguro de salud de 500 €; IVA del vehículo al 50 % | OK | LIRPF art. 30; LIVA art. 95 |
| 46 | IS: micro 19/21 → 17/20; reducida dimensión 23 → 22; nueva creación 15 % | OK | Ley 7/2024 |
| 47 | "Lo que dejas en la sociedad tributa al 15–23 %" | corregido (15–25 %: el tipo general es el 25 %) | Ley 7/2024 |
| 48 | Pago único: quedan 3 meses; pedirlo antes del alta; 4 años; compatible con la tarifa plana | OK | SEPE; BBVA |
| 49 | Beckham: 24 % hasta 600.000 €, 47 % por encima; 5 años de no residencia; 6 ejercicios; modelos 149/151; 6 meses; cónyuge e hijos menores de 25 | OK | LIRPF art. 93 (Ley 28/2022) |
| 50 | Beckham: "las rentas del extranjero, en general, no tributan" | corregido (todos los rendimientos del trabajo tributan, también los de fuera; el resto de rentas extranjeras, en general, no) | LIRPF art. 93.2 |
| 51 | Beckham: la Comisión Europea cuestiona el régimen; más comprobaciones de la AEAT en 2026 | eliminado (no verificado) | — |
| 52 | Error típico 1: 1.650 € × 14 > 1.900 € × 12 | OK (23.100 € frente a 22.800 €) | cálculo |

**Recuento:** 52 afirmaciones revisadas: 33 OK, 11 corregidas o completadas, 3 suavizadas, 4 eliminadas y 1 no verificable en detalle.

**Recorte:** el cuerpo (sin Fuentes) pasa de unas 5.080 a unas 4.530 palabras, sobre todo al condensar las explicaciones repetidas (cotización de las extras, retención, cálculo del RETA, ejemplo del paro, errores típicos que repetían el texto). Se mantienen la estructura, las tablas y "Fuentes", con fuentes añadidas: Garrigues/laboral-social para 2027, la orden de factura electrónica, la nota de la AEAT sobre el RDL 38/2026 y la STS 736/2025.
