# Verificación del capítulo 3 (ahorro), 21 de diciembre de 2026

**Limitación importante:** se había agotado el cupo de búsquedas web de la sesión (200 consultas compartidas entre todos los agentes) antes de que empezara esta revisión, y ninguna búsqueda devolvió resultados. Por eso los datos de 2026 posteriores a junio de 2026 (BCE, IPC, subastas, encuestas del INE, tipos medios del BdE) **no se han podido verificar de forma independiente** y figuran como «no verificable». Lo que sí se ha comprobado: toda la aritmética (con Python), la coherencia interna, el calendario (días de la semana, reglas de fecha de efecto del BCE) y las normas estables, contrastadas con lo que se sabía hasta mediados de 2026. Cuando vuelva a haber búsquedas, conviene repasar las filas marcadas «no verificable».

| Afirmación | Veredicto | Fuente / método |
|---|---|---|
| EAES 2024: media 29.540,26 € (+5,3 %), mediana 24.497,17 € | no verificable (coherente: 2023 = 28.049,94 € × 1,053 ≈ 29.537 €) | INE EAES 2023; cálculo |
| EPF 2025: 35.101 €/hogar (+3,1 %), 14.066 €/persona | no verificable (coherente con EPF 2024 de unos 34.048 €: +3,09 %) | INE EPF 2024; cálculo |
| Vivienda 11.665 € ≈ 33 %; alimentación 5.626 € = 16,0 %; transporte 11,5 % ≈ 4.000 € | OK (aritmética: 33,2 %, 16,03 %, 4.037 €) | cálculo |
| Tasa de ahorro 2T 2026: 11,0 % desestacionalizada, 18,7 % sin desestacionalizar | no verificable | INE CTNFSI (no accesible) |
| Ejemplo de Ana: 850/1.750 = 49 %; 70/20/10 = 1.225 / 350 / 175 €; 2.100 €/año | OK | cálculo |
| Fondo de 6 meses × 1.400 € = 8.400 € | OK | cálculo |
| Cronología del BCE 2024–2025 (4,00 → 3,00 % en 2024 con 4 bajadas; 2,75 → 2,00 % en 2025, efecto 11 jun 2025) | OK | comunicados del BCE (conocimiento previo, contrastado con el calendario) |
| Subida a 2,25 % en junio de 2026: la tabla daba la fecha de decisión (11 jun) en la columna «fecha de efecto» | corregido (efecto 17 jun 2026, miércoles siguiente, como en las demás filas) | regla de efecto del BCE; calendario 2026 |
| Subidas a 2,50 % (efecto 16 sep) y 2,75 % (efecto 23 dic, decisión 17 dic) | no verificable (fechas coherentes: jueves de decisión, miércoles de efecto) | calendario del BCE 2026 |
| IPC de noviembre de 2026 4,0 % (subyacente 2,6 %), octubre 4,9 % | no verificable | INE (no accesible) |
| Repunte energético desde marzo de 2026 | no verificable | — |
| Previsión de CaixaBank Research: 3,00 % a mediados de 2027 | suavizado (previsión genérica, sin cifra ni atribución) | no verificable |
| TIN 3 % mensual ≈ 3,04 % TAE | OK (3,042 %) | cálculo |
| Depósito a 3 meses al 3 % TAE: unos 75 € por cada 10.000 € | OK (74,17 €) | cálculo |
| Tipo medio de nuevos depósitos de hogares, oct. 2026: 2,35 % | no verificable | BdE / BCE (no accesible) |
| Mejores depósitos a 12 meses: 3–3,9 % TAE; cuentas remuneradas 2–3,5 % | no verificable (orientativo, con fecha) | comparadores |
| Depósitos de bancos de otros países de la UE: cobertura de 100.000 € del fondo de su país | OK | Directiva 2014/49/UE |
| Letras: 3, 6, 9 y 12 meses, al descuento, mínimo 1.000 € | OK | Tesoro Público |
| Petición no competitiva al tipo medio; competitiva por encima del marginal no se adjudica | OK | Tesoro Público |
| Precio de una Letra al 3,071 % a 364 días: 969,88 € | OK (969,884 €) | cálculo (base 360) |
| Subastas de Letras de diciembre 2026 (2,732 / 2,921 / 2,987 / 3,096 %) | no verificable (fechas coherentes: 1 dic martes; 9 dic miércoles porque el 8 es festivo) | calendario |
| «Las Letras a 12 meses cotizaron por encima del 3 % por primera vez desde julio de 2024» | corregido: contradice la propia tabla (noviembre ya fue 3,068 %); el titular de la fuente dice «nivel más alto desde julio de 2024» | coherencia interna; titulares de Finect citados en Fuentes |
| Letras sin retención; tributan en la base del ahorro el año de vencimiento o venta | OK | Reglamento del IRPF, art. 75.3; Tesoro |
| «Hacienda lo conoce por la información del Tesoro» | suavizado (revisar datos fiscales y añadirla si falta) | prudencia |
| Letra comprada en nov. 2026 a 12 meses → Renta 2027 (se presenta en 2028) | OK | cálculo de fechas |
| Letras dentro del límite conjunto de 1.000 € de rentas no sometidas a retención | OK | LIRPF art. 96.2.c |
| Repos («cuenta de Letras») con retención | OK | RIRPF |
| Bonos de 3 y 5 años, obligaciones de 10 años o más; cupón con retención del 19 % | OK | Tesoro; RIRPF |
| Subasta del 16 jul 2026: 3 años 2,871 %, 10 años 3,301 % | no verificable (el 16 de julio de 2026 es jueves, coherente) | — |
| Subasta del 10 dic 2026 (cupones), marcada en el texto como «no verificada» | eliminado | sin fuente |
| Fondos monetarios: sin FGD, régimen de traspasos, retención del 19 % al reembolsar | OK | LIRPF art. 94; CNMV |
| Comisión del 1 % frente a un rendimiento del 2,75 %: «más de un tercio» | OK (36 %) | cálculo |
| FGD: 100.000 € por titular y entidad; 50.000 + 80.000 € = 130.000 € y solo 100.000 € cubiertos | OK | RD 2606/1996; BdE |
| FGD: cobertura independiente de 100.000 € para valores | OK | RD 2606/1996 |
| Exclusiones del FGD: «cesiones temporales de activos» | corregido (sustituido por «pagarés y otros valores de deuda emitidos por la propia entidad», exclusión que sí consta) | RD 2606/1996, art. 4 |
| Entidades de dinero electrónico: fondos salvaguardados, sin FGD | OK | RDL 19/2018; BdE |
| Transferencias inmediatas en euros no pueden costar más que las ordinarias | OK | Reglamento (UE) 2024/886 (desde el 9 ene 2025 en la zona del euro) |
| Reclamación al banco: «si en un mes no te responden» | corregido (un mes en general; 15 días hábiles en servicios de pago) | Portal del Cliente Bancario (BdE) |
| Cuenta de pago básica: máximo 3 €/mes, 120 operaciones al año, Orden ECE/228/2019; gratuita en vulnerabilidad | OK | Orden ECE/228/2019; RD 164/2019 |
| Cambiar de banco «es gratuito» | suavizado (servicio regulado que gestiona el banco nuevo) | RDL 19/2017 |
| Tabla de inflación (0 %: 8.839 €; 2 %: 10.837 € / 9.578 €; 3,071 %: 11.307 € / 9.994 €; 3,5 %: 11.500 € / 10.164 €) | OK | cálculo |
| Pérdida de 1.160 € de poder adquisitivo en 5 años | OK (1.161 €) | cálculo |
| «Una cuenta al 2 % reduce la pérdida a la mitad» | corregido (pasa del 11,6 % al 4,2 %: algo más de un tercio) | cálculo |
| Escala del ahorro 19/21/23/27/30 % desde 2025 | OK | Ley 7/2024 |
| Retención del 19 % sobre intereses; 300 € → 57 € de retención, 243 € netos | OK | RIRPF; cálculo |
| Regalos por abrir un depósito: rendimiento en especie con ingreso a cuenta | OK | LIRPF |

**Otras correcciones de estilo:** «bate la inflación» (no «bate a»); «conviene destinarlo a la inversión» en lugar de «debe pensar en inversión»; el cierre mensual de la checklist ya no contradice la revisión semanal de 10 minutos del texto; la nota de fuentes ahora se dirige al lector. El registro (tú) ya era coherente. En el texto no se promociona ningún producto comercial: las plataformas y los comparadores solo aparecen como fuentes.

## Verificación online (21-12-2026)

Quince búsquedas web (solo fragmentos de resultados; no se pudieron abrir las páginas). Se ha contrastado con dos fuentes cuando ha sido posible.

| Afirmación | Resultado | Fuente |
|---|---|---|
| BCE: 2,25 % (decisión 11 jun, efecto 17 jun 2026), primera subida desde 2023 | confirmado | BCE/BdE (mp260611); Euronews; Morningstar («primera desde sept. 2023») |
| BCE: 2,50 % (decisión 10 sep, efecto 16 sep); sin cambios el 29 oct | confirmado | BCE mp260910 y mp261029; Rankia; InvestingLive |
| BCE: 2,75 % (decisión 17 dic, efecto 23 dic) | confirmado | BdE mp261217; Raisin; CentralBanking |
| Repunte energético desde marzo de 2026 | confirmado en parte (subidas «por el encarecimiento de la energía» tras la guerra en Oriente Próximo); añadida la causa | Rankia; Euronews; BCE |
| Previsión de CaixaBank Research: 3,00 % a mediados de 2027 | confirmado (expectativa de mercado citada por CaixaBank Research): atribución restaurada | CaixaBank Research, Observatorio BCE-87 |
| IPC nov. 2026 4,0 % (subyacente 2,6 %), oct. 4,9 % | confirmado (definitivo 15 dic; adelantado 4,1 %) | INE IPC1126; Vozpópuli; Democrata |
| IPCA nov. 4,1 % (solo en el JSON) | no verificable | — |
| Letras 12 m (1 dic): marginal 3,096 %, medio 3,071 %, nov. 3,068 %; máximo desde jul. 2024 | confirmado | Finect; Raisin; BOE 14 dic 2026 |
| Letras 6 m (1 dic): marginal 2,921 %, nov. 2,845 % | confirmado (una fuente para el 2,921 %; nov. también en Bankkers) | Raisin; Bankkers |
| Letras 3 m y 9 m (9 dic): 2,732 % y 2,987 %; 9 m máximo desde sept. 2024; nov. 2,665 % y 2,946 % | confirmado | Finect; Raisin (nov.); BdE (convocatoria) |
| Letras 3 m: tipo medio 2,723 % | no verificable | — |
| EAES 2024: media 29.540,26 € (+5,3 %), mediana 24.497,17 €, publicada el 28 may 2026 | confirmado (mediana vía Europa Press) | INE EAES2024; Europa Press; Bankinter |
| EPF 2025: 35.101 € (+3,1 %), 14.066 €/persona; vivienda 11.665 € (≈ un tercio); alimentación 5.626 € | confirmado (EPF 2024: 34.044 €) | INE EPF2025; Bolsamanía/Europa Press |
| EPF 2025: transporte 11,5 %; ocio 1.772 € | no verificable | — |
| Tasa de ahorro 2T 2026: 11,0 % desestacionalizada; 18,7 % sin desestacionalizar | confirmado | INE CTNFSI2T26; euribor.com.es |
| «La más baja desde 2023»; renta +5,5 % y consumo +7,1 % | no verificable: sustituido por lo que dice el INE (−6 décimas; la renta crece menos que el gasto; 19,9 % un año antes) | INE CTNFSI2T26 |
| Tipo medio de nuevos depósitos de hogares, oct. 2026: 2,35 % (2,39 % hasta un año) | confirmado (sept.: 2,26 %; añadido) | BdE serie 866012 vía Finanzas Tres Noticias; nota BCE/BdE 2 dic |
| Mejores depósitos a 12 meses: 3–3,9 % TAE | confirmado (Raisin hasta 3,80 % a 9 dic; HelpMyCash hasta 3,92 %) | Raisin; HelpMyCash |
| Cuentas remuneradas 2–3,5 % TAE | no verificable (sin búsqueda; se mantiene orientativo) | — |
| Subasta del 16 jul 2026: 3 años 2,871 %, 10 años 3,301 % | confirmado | Bolsamanía/Europa Press; Merca2; BdE |
| Monetarios en torno al 2 % a mediados de 2026 | no verificable (sin búsqueda) | — |
| «Hacienda lo conoce…» y «cambiar de banco es gratuito» | sin cambios (se mantiene la redacción suavizada) | — |
