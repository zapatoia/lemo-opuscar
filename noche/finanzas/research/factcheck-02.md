# Verificación de datos: capítulo 2 (Invertir)

Revisión: 21 de diciembre de 2026. Límite importante: el cupo de búsquedas web compartido de la sesión se agotó tras dos búsquedas, así que solo el IPC de noviembre de 2026 y SPIVA se contrastaron en la web durante esta revisión. Las normas anteriores a mediados de 2026 se comprobaron con conocimiento propio de la legislación (LIRPF, Ley 7/2024, TJUE C-788/19, MiCA, DAC8, ESMA) y con el archivo de investigación `02-invertir.json`. Las noticias de la segunda mitad de 2026 (Financia Europa, DAC8 en España, sentencia del TSJ) no se pudieron contrastar y se han suavizado o eliminado. Toda la aritmética se recalculó con Python.

| Afirmación | Veredicto | Fuente |
|---|---|---|
| IPC de noviembre de 2026: adelantado 4,1 %, definitivo 4,0 %; octubre 4,9 % | OK (el recuadro citaba solo el adelantado: se cambió por el definitivo) | INE, IPC1126 y adIPC1126 (búsqueda web) |
| Inflación media 2000–2025 ≈ 2,4 % anual; acumulada ≈ 84 % | OK (recalculado: media geométrica 2,37 %, acumulada 83,95 %) | Medias anuales del INE (2023–2025 contrastadas; resto según el archivo de investigación) |
| 10.000 € de 2000 equivalen a unos 5.440 € en 2025 | Corregido en el recuadro (decía 5.400 € y una frase confusa) | Cálculo propio: 10.000 / 1,8395 = 5.436 |
| Al 4,1 % durante 10 años, 10.000 € → 6.690 € | OK | Cálculo propio: 6.691 € |
| Zona euro 3,7 % en noviembre de 2026; energía +18,1 % | Suavizado (se quitó el +18,1 %, no contrastado) | Euronews / Eurostat (no contrastado en esta revisión) |
| "Solo las acciones" han batido a la inflación | Suavizado ("sobre todo las acciones, entre los activos financieros") | Criterio editorial |
| Tabla de 200 €/mes a 30 años (98.000 / 163.000 / 234.000 €) | OK (aclarado el método: tipo mensual equivalente; con tipo nominal/12 saldría 98.500 / 166.500 / 244.000 €) | Cálculo propio |
| Más de dos tercios del valor final al 7 % es rentabilidad | OK (70 %) | Cálculo propio |
| 7 % nominal con inflación 2–2,5 % ≈ 4,5–5 % real | OK | Cálculo propio |
| MSCI World: unas 1.300–1.400 empresas de 23 países desarrollados | OK | MSCI (conocimiento previo) |
| Yearbook 2026: EE. UU. 6,6 % real, bonos 1,6 % real, letras 0,5 % real; desarrollados 8,5 % nominal | No verificable en esta revisión (se mantiene atribuido a UBS) | UBS GIRY 2026, nota de prensa (archivo de investigación) |
| Renta variable global 2000–2024 ≈ 3,5 % real | Suavizado (atribuido al resumen de Cambridge) | Cambridge Judge Business School |
| MSCI World EUR desde 2000 ≈ 6,7 %; Curvo ≈ 8,4 % a 40 años | Suavizado (depende de la fecha de corte) | Ficha MSCI; Curvo |
| Caída del MSCI World EUR del −53,6 % (2001–2009) | OK (fuente única: ficha MSCI) | MSCI World EUR factsheet |
| 2022: −12,78 % MSCI World EUR neto | OK | Fichas MSCI |
| Caídas puntocom ≈ −50 %, 2008 ≈ −55 %, COVID −30/−35 % y plazos de recuperación | OK como aproximaciones (ya señaladas como tales) | Finanztip, Stiftung Warentest |
| Para recuperar una caída del 55 % hace falta un +122 % | OK | Cálculo propio |
| SPIVA Europe 2025: 81,8 % a 1 año y 97,0 % a 10 años (renta variable europea) | OK | S&P DJI / Indexology (búsqueda web) |
| SPIVA: 71 % de los fondos globales en EUR por detrás en 2025 | No verificable (atribuido al informe) | SPIVA Europe YE 2025 |
| SPIVA: 98 % de los fondos globales en EUR por detrás a 10 años (fuente secundaria) | Eliminado (no confirmado) | — |
| TER Fidelity MSCI World P 0,12 %, Vanguard Global Stock 0,18 %, Amundi MSCI World ≈ 0,30 % | OK (orientativo) | OCU, Rankia |
| ETF globales UCITS 0,07–0,25 % | Corregido a ≈ 0,05–0,25 % (hay ETF del MSCI World por debajo del 0,07 %) | Conocimiento de mercado |
| Fondos activos 1,2–2 % | No verificable (ya marcado como orientativo) | — |
| Tabla de comisiones (297.000 / 274.000 / 215.000 €; −23.500 / −82.700 €) | OK (cálculo con tipo mensual equivalente: 297.400 / 273.900 / 214.700 €) | Cálculo propio |
| 1,6 puntos al año se comen más que todo lo aportado (82.700 € frente a 82.000 €) | OK (por poco) | Cálculo propio |
| Traspaso sin tributar entre fondos (art. 94 LIRPF) | OK | LIRPF art. 94; manual práctico de la AEAT |
| Ejemplo del traspaso: 20.000 € de ganancia → unos 4.000 € de impuesto | OK (4.080 €) | Cálculo propio |
| ETF excluidos del traspaso, también los extranjeros desde la Ley 11/2021 | OK; añadida la mención al régimen transitorio para ETF comprados antes de 2022 | Ley 11/2021; LIRPF DT 37.ª |
| Fondos extranjeros con forma de sociedad: más de 500 socios y no más del 5 % en 12 meses | OK; corregida la cita (decía art. 94.2.a; es el art. 94.1) | LIRPF art. 94.1; guía fiscal CNMV |
| Cuenta Financia Europa: RDL 26/2026 no convalidado; RDL 29/2026 convalidado 35–34; 150.000 €; 10.000 € exentos | No verificable / suavizado (se quitó el recuento de votos; todo atribuido a la prensa) | Finect (no contrastado en BOE) |
| Escala del ahorro 19/21/23/27/30 % (6.000 / 50.000 / 200.000 / 300.000 €) desde 2025 | OK | Ley 7/2024; AEAT |
| Ejemplo: 8.000 € de ganancia → 1.560 € (19,5 %) | OK | Cálculo propio |
| Retención del 19 % sobre dividendos, intereses y reembolsos de fondos | OK | LIRPF / Reglamento |
| FIFO para valores homogéneos; ejemplo de 600 € | OK | LIRPF art. 37.2 |
| Compensación cruzada del 25 % y arrastre de 4 años; ejemplo 1.000 / 2.000 € | OK | LIRPF art. 49 |
| Regla de los dos meses (un año si no cotizan), art. 33.5 | OK | LIRPF art. 33.5 f) y g) |
| Distintas clases de un fondo no son homogéneas (DGT) | OK (fuente secundaria que cita a la DGT) | Primera Lectura / DGT |
| Retención del 15 % en EE. UU. con W-8BEN; deducción por doble imposición (art. 80); ejemplo de 40 € | OK | Convenio España–EE. UU.; AEAT |
| Sentencia del TSJ de Madrid de 2026 sobre el límite del convenio | Eliminado (no verificable) | — |
| Modelo 720: más de 50.000 € por categoría, del 1 de enero al 31 de marzo; TJUE C-788/19 y Ley 5/2022 | OK | AEAT; TJUE; Ley 5/2022 |
| Acciones españolas en un bróker extranjero cuentan para el 720 | Suavizado (se pide confirmarlo) | No contrastado |
| Modelo 721: criptomonedas en el extranjero por encima de 50.000 € | OK | Orden HFP/886/2023 |
| D-6: solo participaciones significativas desde 2022 | OK (ya matizado) | Orden ICT/1408/2021 |
| Vanguard 2012: invertir de golpe gana unas dos de cada tres veces | OK | Vanguard, *Dollar-cost averaging just means taking risk later* (2012) |
| Ejemplos de "110 − edad" y de rebalanceo 85/15 → 80/20 | OK | Cálculo propio |
| MiCA desde el 30-12-2024; transitorio español hasta el 1-7-2026; cierre del registro del Banco de España | OK | Reglamento (UE) 2023/1114; CNMV; Banco de España |
| Permuta entre criptomonedas tributa; FIFO por moneda; staking como rendimiento del capital mobiliario | OK | AEAT; consultas de la DGT |
| DAC8 se aplica desde el 1-1-2026; primeros intercambios en 2027 | OK | Directiva (UE) 2023/2226 |
| La ley española de DAC8 decayó; expediente de infracción INFR(2026)0060 | Suavizado (se quitó el número del expediente; atribuido a la prensa) | Cryptoimpuestos, Criptoinforme (no contrastado) |
| Modelo informativo 175 | Eliminado el número (no verificable) | — |
| Sumar propone la base general para las criptomonedas (hasta el 47 %) | OK (fechado en 2025) | Bolsamanía |
| ESMA: el 74–89 % de las cuentas minoristas de CFD pierden; pérdidas de 1.600 a 29.000 € | OK | ESMA, nota de prensa de 2018 |
| La CNMV detectó 458 chiringuitos en 2025 | Suavizado ("cientos de advertencias al año") | No contrastado |
| Costes de los roboadvisors (Indexa, MyInvestor, Finizens, inbestMe) | No verificable (ya marcados como orientativos; se añade que no se contrastaron con las webs oficiales) | Finect, Rankia |

**Resumen:** 54 afirmaciones revisadas: 35 correctas, 4 corregidas (contando las dos marcadas como "OK;" con un cambio), 7 suavizadas, 5 no verificables (una de ellas también suavizada) y 3 eliminadas. Todas las cuentas cuadran; solo se ha aclarado el método de capitalización. Además, se quitaron las notas en primera persona ("no he podido…"). El registro ya era de tú, y el capítulo no recomendaba ningún producto como "el mejor". El texto pasó de 5.286 a unas 5.370 palabras.
