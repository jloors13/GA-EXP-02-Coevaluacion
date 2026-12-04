# GA-EXP-02 - FORM: Coevaluación de la exposición del Primer Corte

**Estudiante:** Loor Suarez Jordan Josue. **Equipo propio:** LPQZ. **Tema propio:** RMI (excluido del informe).
**Asignatura:** ISR-701 Aplicaciones Distribuidas. Séptimo nivel, paralelo B. UTEQ, SPA 2026-2027.
**Docente:** Gleiston Cicerón Guerrero Ulloa, PhD.
**Sesión confirmada por el estudiante:** 26 de noviembre de 2026.

Repositorio público: https://github.com/jloors13/GA-EXP-02-Coevaluacion

## Estado y alcance

Plantilla técnica, NO informe de evaluación terminado. No contiene observaciones, niveles, notas, fortalezas ni mejoras redactadas por IA. Se incluyen seis bloques activos por tema, no una lista de equipos presentes; el bloque RMI queda sin incluir por corresponder al equipo propio. Completar personalmente desde las hojas manuscritas, conservar una sección por equipo observado y eliminar los bloques que no correspondan. Si hubo sesiones adicionales, corregir la fecha en cada sección.

La guía prohíbe IA para redactar las evaluaciones. La ayuda de esta preparación se limita a estructura, carátula, configuración y cálculo. No se han incorporado las evaluaciones de borradores previos.

## Abrir en Visual Studio Code

Abrir GA-EXP-02.code-workspace o esta carpeta. Se incluye recomendación de LaTeX Workshop; la extensión es opcional. Para compilar, instalar TeX Live o MiKTeX con pdfLaTeX y los paquetes de los preámbulos (babel español, lmodern, geometry, graphicx, hyperref, array, tabularx y amsmath). La primera ejecución de MiKTeX puede requerir instalar paquetes.

## Clonar y compilar

```sh
git clone https://github.com/jloors13/GA-EXP-02-Coevaluacion.git
cd GA-EXP-02-Coevaluacion
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error caratula_sga.tex
pdflatex -interaction=nonstopmode -halt-on-error caratula_sga.tex
```

En Windows: `powershell -ExecutionPolicy Bypass -File ./compilar.ps1`. En VS Code: Ctrl+Shift+B. Se generan informe.pdf y caratula_sga.pdf en la raíz. Los PDF se versionan; los auxiliares se ignoran.

## Completar las secciones

1. Revisar datos.tex. La carátula conserva los datos y el logotipo de Caratula.docx, con el título de esta tarea.
2. En informe.tex conservar los inputs de equipos realmente observados. Excluir el bloque del equipo LPQZ; duplicar bloques si hubo varios equipos con el mismo tema.
3. En cada archivo de secciones/: equipo e integrantes, tema, fecha, inicio, fin, duración, seis niveles 0–4 y evidencia concreta por dimensión. Registrar diapositiva, minuto, concepto, error, resultado de demostración o pregunta y respuesta. No sustituir evidencia por opiniones.
4. Escribir la cuenta, una fortaleza específica y una mejora accionable, personalmente.
5. Añadir tus fotos a hojas_campo/ y ajustar FotoCampo si cambias los nombres. Sin foto aparece un aviso para permitir compilar la plantilla; ese aviso NO satisface la entrega.
6. Recompilar y subir fuentes, PDF y fotos al repositorio. Comprobar acceso público sin sesión y revisar todos los PDF.
7. En el SGA subir SOLO caratula_sga.pdf, una página con la URL completa en una sola línea. informe.pdf permanece en el repositorio.

## Guía de revisión D1–D6

| Dimensión | Peso | Condiciones indicadas para nivel 4 |
|---|---:|---|
| D1 Cumplimiento | 10 | Conceptos clave, demostración en vivo, comparación y recomendación. |
| D2 Fundamentación | 20 | Al menos 5 conceptos sin errores, concordantes con fuentes oficiales. |
| D3 Desarrollo técnico | 15 | Demostración en procesos distintos, un fallo, 2 alternativas y 3 criterios medibles. |
| D4 Análisis | 20 | Cuándo usar y no usar, 2 razones ligadas a un caso concreto, limitaciones. |
| D5 Comunicación | 25 | Sin lectura, T ±2 minutos, respuesta técnica precisa, diapositivas legibles, todos exponen. |
| D6 Fuentes | 10 | Fuentes visibles en cada dato o figura, primarias o indexadas, referencias IEEE. |

Nivel 4 solo si se cumple todo; ante duda entre dos niveles, usar el inferior. No se han inventado descriptores para niveles 0–3. Errores graves que bajan D2 según la guía: WebSocket sobre UDP, JMS como protocolo, gRPC con JSON, TCP que conserva límites de mensajes, concurrencia igual a paralelismo, GET para modificar datos.

## Cálculo

`N = (10*D1 + 20*D2 + 15*D3 + 20*D4 + 25*D5 + 10*D6) / 4 * 0.1`.

Calculadora opcional con Python 3: `python scripts/calcular_nota.py 4 3 3 3 4 2`.
El ejemplo de la guía suma 325 y da 8.125 (8.1 a una decimal); no corresponde a ningún equipo de esta plantilla. La nota final de exposición la asigna el docente con la mediana de los pares y su evaluación.

## Comprobaciones de entrega

- P1: PDF del SGA de una página, URL en una línea, repositorio existente y público.
- P2: al clonar deben compilar los .tex con este README.
- P3: cierre a las 23:59 del día de la sesión. Si la sesión fue el 26/11/2026, ese cierre fue el 26/11/2026 a las 23:59. No se altera la fecha ni se acredita una entrega a tiempo mediante este proyecto.
- P4: evidencias propias, reales, sin copia ni generación por IA; referencias existentes.
- P5: informe y hoja de campo de todos los equipos observados, excepto el propio; asistencia requerida.
- P6: un informe con tres o más dimensiones sin evidencia recibe cero. Completar las seis.

Rúbrica del informe: I1 completitud (20), I2 objetividad (30), I3 coherencia (25), I4 cálculo (10), I5 retroalimentación (15). El nivel de cada criterio es el del informe peor resuelto. Una diferencia de 2 o más niveles con el docente sin justificación cuenta como incoherencia.

`Nota = (20*I1 + 30*I2 + 25*I3 + 10*I4 + 15*I5) / 4 * 0.1`, menos las penalizaciones de la guía por indicios de IA (−1.5 con dos, −3.0 con tres o más).

## Archivos principales

- caratula_sga.tex y datos.tex: carátula y datos editables.
- informe.tex, preambulo.tex, secciones/: informe editable.
- assets/uteq.jpeg: imagen institucional de la carátula suministrada.
- hojas_campo/: fotografías del estudiante, pendientes.
- compilar.ps1 y .vscode/: compilación desde VS Code.
- scripts/calcular_nota.py: cuenta a partir de seis niveles ingresados por el estudiante.
