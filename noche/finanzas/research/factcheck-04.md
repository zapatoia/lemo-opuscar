# Fact-check capítulo 4 (Vivienda) — 21/12/2026

Método: búsqueda web (el presupuesto de búsquedas compartido se agotó tras 4 consultas; guiafiscal.es y bm.consulting no son accesibles desde esta sesión), conocimiento normativo contrastado y recálculo en Python de todos los ejemplos (amortización francesa). Lo que no se pudo contrastar en dos fuentes se ha suavizado («según…», «aprox.»).

| # | Afirmación | Veredicto | Fuente |
|---|---|---|---|
| 1 | Euríbor 12m noviembre 2026 = 3,314 % (vs 2,217 % nov. 2025) | OK | BdE (nota 1/12/2026, URL con la cifra); Forbes (2,217 % nov. 2025); Rankia (provisional 3,311 %) |
| 2 | Euríbor octubre 2026 = 3,239 % | Añadido a la tabla | Nota BdE octubre 2026 |
| 3 | Septiembre 2026 = 3,247 %, «primera vez en dos años» | Corregido: aprox. 3,24 % (fuentes dan 3,243–3,247), primera media >3 % desde ago. 2024 | euribor.com.es, Housfy, iAhorro |
| 4 | Febrero 2,221 % / junio 2,798 % 2026 | Suavizado (aprox., prensa) | No verificable en fuente oficial |
| 5 | «Dic. 2025 suelo del ciclo» | Corregido: nov. 2025 (2,217 %) y feb. 2026 fueron más bajos; ahora «fin del ciclo de bajadas» | BdE/Forbes |
| 6 | BCE subió tipos jun., sep. y dic. 2026 | Suavizado (remite al BCE) | No verificable |
| 7 | Diciembre 2026 provisional ~3,32 % | Suavizado | No verificable |
| 8 | Históricos dic. 2022–2024, máximo oct. 2023 4,160 % | OK | BdE (series conocidas) |
| 9 | Cuotas 829/945 €, ~115 €/punto | OK (recalculado) | Python |
| 10 | INE oct. 2026: 3,03 %, 64,2 % fijo, 3,07 % | No verificable (se mantiene con cita INE) | INE H1026 (no accesible) |
| 11 | Rangos TIN fija 2,30–2,75 %, variable E+0,55–1,0 | Suavizado («según los comparadores»); eliminada cifra de «<2 % brókers» | Rankia/Finect (no accesibles) |
| 12 | Capacidad de préstamo 235–260 k€ con 1.000–1.100 € | OK; precio máximo corregido a 295–320 k€ | Python |
| 13 | Aval ICO hasta 31/12/2027, <36 años, 20 % | OK/suavizado («según la adenda en el BOE») | BOE 2/7/2026; HelpMyCash |
| 14 | 10.453 avales firmados | Suavizado («unos diez mil, según la prensa») | No verificable |
| 15 | ITP general por CCAA (tabla) | OK en tipos generales; ver detalle abajo | Taxdown, Rankia, INEAF, normativa autonómica |
| 16 | Valencia ITP 9 % desde 1/6/2026 (antes 10 %) | OK, fecha suavizada a «junio de 2026» (fuentes dicen 1/6 o 30/6) | Taxdown, Rankia, INEAF, ATV (presentación DG Tributos) |
| 17 | Valencia jóvenes 6 % (≤180.000 €) / 8 % | Suavizado (una sola fuente) | Taxdown/prensa |
| 18 | Valencia AJD 1,4 % (antes 1,5 %) | OK | Taxdown, guiafiscal (snippet), INEAF |
| 19 | Canarias AJD 0,75 % | Suavizado («según la mayoría de fuentes»); eliminado «1 %» | Agregadores; no confirmado en ATC |
| 20 | Baleares tipo reducido jóvenes 4–5 % | Corregido: Baleares aplica bonificaciones para jóvenes que pueden llegar a la exención | Normativa balear 2023 (conocimiento) |
| 21 | Cataluña «10 % hasta 600.000 € (escala 11–13 %)» | Corregido/suavizado: 10 %, más alto en viviendas caras | No verificable la escala 11–13 % |
| 22 | Tipos reducidos concretos de Asturias, Cantabria, La Rioja, CyL, Extremadura (con umbrales) | Suavizado (sin cifra o sin umbral exacto) | No verificable |
| 23 | Resto de AJD (Madrid 0,75; And./Ast. 1,2; Rioja 1; forales 0,5; resto 1,5 %) | OK | Agregadores, normativa |
| 24 | IVA 10 % / 4 % VPO régimen especial; IGIC en Canarias | OK | Ley IVA |
| 25 | Ley 5/2019: banco paga notaría, registro, gestoría; cliente tasación; AJD hipoteca banco (RDL 17/2018) | OK | BOE, BdE Cliente Bancario |
| 26 | Notaría 800–1.000 €, registro 400–600 € | Corregido a 600–1.000 € y 300–600 € (total 1.800–2.500 € se mantiene) | OCU, aranceles RD 1426/1427/1989 |
| 27 | Ejemplo gastos Madrid 17.100 € / Valencia 24.600 €, ahorro 67.100/74.600 € | OK (recalculado) | Python |
| 28 | Obra nueva: 29.000 € Madrid / 30.600 € Valencia | OK (recalculado) | Python |
| 29 | Tabla cuotas 816/851/898/724/938/1.052/831 € | OK (recalculado; variables sobre capital pendiente tras año 1) | Python |
| 30 | Intereses totales variable «~140.000 €» | Corregido: ~135.000 € incluyendo el primer año al 1,85 % | Python |
| 31 | Empate variable/fija con Euríbor ~2,5 % | OK (punto de empate ~2,55 %) | Python |
| 32 | «El banco solo puede exigir seguro de daños» | Corregido: puede exigir también un seguro que garantice el préstamo, pero debe aceptar pólizas equivalentes (art. 17 Ley 5/2019) | Ley 5/2019 |
| 33 | Comisiones amortización 0,25/0,15 % variable; 2/1,5 % fija | OK | Ley 5/2019 art. 23; BdE |
| 34 | Cambio variable→fijo: 0,05 % los 3 primeros años | OK (texto original art. 23.6 Ley 5/2019; el 0,15 % es la opción de 5 años en variable) | Ley 5/2019 |
| 35 | Ejemplo amortización: saldo 178.039 €, cuota 755 €, ahorro 8.700/20.500 €, 252 meses | OK (recalculado) | Python |
| 36 | Subrogación: 15 días para igualar | OK (precisado: naturales) | Ley 2/1994 mod. |
| 37 | LAU: 5/7 años, 3 de prórroga tácita, fianza 1 mes + 2, agencia al propietario, desistimiento 6 meses | OK | LAU / Ley 12/2023 |
| 38 | IRAV noviembre 2026 = 2,32 % | Suavizado (solo Rankia); octubre 2,57 % OK (varias fuentes) | Rankia; Raisin, Demócrata, euribor.com.es |
| 39 | RDL 29/2026, tope 2 % hasta 31/12/2027 | Suavizado («según la prensa») | Idealista 15/12/2026, Rankia |
| 40 | 317 municipios tensionados | Suavizado («según el recuento de la OCU») | OCU (no accesible) |
| 41 | Deducción Cataluña máx. 1.000 € | Suavizado (máximo según caso) | No verificable; el máximo histórico era menor |
| 42 | Madrid 30 %/1.237,20 €; Andalucía 15 %/1.200 € | OK | AEAT manual autonómico |
| 43 | Precios idealista nov. 2026 (España 2.981 €/m², +10,4 %) | No verificable (se mantiene con cita) | Idealista |
| 44 | Valencia 3.485 €/m²; alquiler 14,3/16,3 €/m² | Suavizado (aprox. 14–16) | No verificable |
| 45 | Ejemplo comprar/alquilar 15.300 €/año; alquiler 1.150–1.300 €/mes | Corregido alquiler a 1.120–1.280 € (80 m² × 14–16) | Python |
| 46 | Ratio Madrid ~23 veces | OK (22,8) | Python |
| 47 | Cédula de habitabilidad «obligatoria en Valencia» | Corregido: licencia/declaración responsable de segunda ocupación | Normativa valenciana |

JSON: `itp_by_ccaa` y `ajd_by_ccaa` sin cambios de valores (tipos generales verificados o suavizados en notas); notas actualizadas. Ajustados además gastos de notaría/registro, añadido Euríbor octubre y nota sobre IRAV.

## Verificación online (21-12-2026)

Ronda con 15 búsquedas web (solo fragmentos de resultados; sin abrir páginas). Revisadas las filas «No verificable» y «Suavizado».

| Afirmación | Resultado | Fuente |
|---|---|---|
| #4 Euríbor feb. 2026 = 2,221 % | Confirmado; restaurada la cifra exacta | Forbes (cita BdE), euribor.com.es (media oficial 20/20) |
| #4 Euríbor jun. 2026 = 2,798 % | Confirmado; restaurada la cifra exacta | AHE índices junio 2026, Finect («confirmado por BdE»), OCU |
| #6 BCE subió tipos en 2026 | Confirmado: tres subidas en 2026; la última, +25 pb el 17/12/2026, depósito 2,75 %, OPF 2,90 % desde 23/12. Fechas de jun./sep. no confirmadas, no se citan | BdE mp261217.pdf, CaixaBank Research, Investinglive |
| #7 Dic. 2026 provisional | Precisado a aprox. 3,31–3,32 % (mediados de mes); sigue sin dato oficial | euribor.com.es (3,314 % con 9/23 sesiones; 3,317 % el 11/12), Merca2 (3,339 % el 7/12) |
| #10 INE oct. 2026: 3,03 %, 64,2 % fijo, 3,07 % | Confirmado (provisional); añadido 2,96 % variable y 41.626 hipotecas (−19,6 %) | euribor.com.es 18/12/2026, Brainsre (citan INE H1026) |
| #14 ~10.000 avales ICO | Sin verificar (no buscado por límite); se mantiene suavizado | — |
| #17 Valencia jóvenes 6 % (≤180.000 €) / 8 % | Confirmado en varias fuentes; quitado «según la prensa» (añadida renta limitada) | Rankia, Taxdown, Gibobs, InfoITP |
| #19 Canarias AJD 0,75 % | No buscado; se mantiene suavizado | — |
| #21 Cataluña escala ITP | Confirmado: 10 % ≤600.000 €, 11 % ≤900.000 €, 12 % ≤1,5 M€, 13 % por encima (desde 27/6/2025, DL 5/2025). RSM da cortes distintos para 12–13 % (discrepancia menor) | Taxdown, Guía Fiscal, Rankia |
| #22 Asturias jóvenes | Añadido 4 % hasta 150.000 € / 6 % exceso (art. 32 bis, 2026), con nota «según agregadores»; edad discrepante (35/36). Escala general 9–10 % no reconfirmada | Taxdown, Inizia Inmobiliaria |
| #22 Cantabria | Novedad: Ley 5/2026 (desde 1/5/2026) vivienda habitual 7 % ≤300.000 € y 9 % exceso; 4 % <40 años con vivienda ≤300.000 €. Tipo general 9 % sin cambios | Taxdown, Guía Fiscal |
| #22 La Rioja | Confirmado: 4 % <40 años (3 % en municipios en despoblación) desde marzo 2025; general 7 % | Taxdown, Guía Fiscal, Fiscal-Impuestos |
| #22 Castilla y León | 4 % <36 con valor ≤200.000 € (una guía); 0,01 % rural <10.000 hab. Suavizado «según agregadores» | Guía Fiscal, Taxdown, hipotecas.me |
| #22 Extremadura | Escala 8/10/11 % (cortes 360.000/600.000 €) confirmada; 4 % <36 con vivienda ≤200.000 € y límite de renta (Ley 2/2026) | Guía Fiscal, Taxdown, hipotecas.me |
| #38 IRAV nov. 2026 = 2,32 % | Sigue con una sola fuente; se mantiene suavizado | Rankia |
| #41 Deducción alquiler Cataluña | Precisado: 10 %, máx. históricamente 300 € (600 € conjunta); manual AEAT Renta 2025 recoge hasta 1.000 € (familias numerosas/monoparentales) | AEAT manuales 2020–2025, Supercontable |
| #43 Idealista nov. 2026: 2.981 €/m², +10,4 % | Confirmado (precio de oferta; serie recalculada desde jul. 2026) | Forbes, Housfy |
| #44 Valencia 3.485 €/m²; alquiler 14–16 €/m² | No buscado; se mantiene suavizado | — |

JSON: ningún tipo general de ITP/AJD cambia (`itp_by_ccaa` y `ajd_by_ccaa` con los mismos valores). Actualizados `euribor_12m.december_2026_provisional` (3,32 → 3,315), `euribor_12m.notes` y `itp_by_ccaa._notes`.
