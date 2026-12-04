# GA-EXP-02 - FORM — Coevaluación de la exposición del Primer Corte

**Evaluador:** Loor Suarez Jordan Josue. **Modalidad:** individual.
Aplicaciones Distribuidas (ISR-701), séptimo nivel, paralelo B, UTEQ, SPA 2026-2027.

Repositorio público: https://github.com/jloors13/GA-EXP-02-Coevaluacion

## Estado

Borrador parcial con dos equipos: Sánchez, Loor y Zambrano (computación paralela y RabbitMQ), y ACMM (nube y Spotify). No está listo para entregar: faltan equipos, datos de la sesión, fotos manuscritas y validación del contenido. Los nombres de equipos identifican a los evaluados; no son coautores de este trabajo.

## Compilación reproducible

Ejecutar desde la raíz del repositorio. Requisitos: una distribución TeX Live o MiKTeX con pdfLaTeX y los paquetes `babel` (español), `fontenc`, `inputenc`, `lmodern`, `microtype`, `geometry`, `xcolor`, `colortbl`, `tabularx`, `array`, `ragged2e`, `amsmath`, `xurl`, `hyperref`, `graphicx` y `url`.

```sh
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error caratula_sga.tex
pdflatex -interaction=nonstopmode -halt-on-error caratula_sga.tex
```

Alternativa con Tectonic 0.17 o posterior (descarga los paquetes necesarios en la primera ejecución):

```sh
tectonic informe.tex
tectonic caratula_sga.tex
```

Se generan `informe.pdf` y `caratula_sga.pdf`. El segundo debe conservar una sola página y la URL completa en una sola línea.

## Archivos

- `informe.tex`: documento principal basado en la plantilla oficial.
- `preambulo.tex`: preámbulo de la plantilla oficial.
- `datos.tex`: único nombre de evaluador, paralelo, fecha de sesión y URL.
- `secciones/`: una sección por equipo observado.
- `hojas_campo/`: fotos o escaneos legibles de las hojas llenadas a mano; aún pendientes.
- `caratula_sga.tex`: carátula individual para la entrega de una página en el SGA.
- `assets/uteq.jpeg`: imagen institucional tomada de la carátula de referencia aportada.
- `datos/observaciones.json`: notas aportadas y comprobaciones pendientes.

## Completar antes de entregar

1. Confirmar fecha real, horas de inicio/fin y tiempo autorizado de cada exposición.
2. Cotejar textos y niveles con las hojas de campo; añadir los demás equipos observados y excluir el propio.
3. Confirmar la ficha aplicable a nube. No asignar un código T1–T7 inventado.
4. Justificar D3 de ACMM: el nivel 4 de la conversación permanece sin validar. No consta aún el caso de fallo ni el número de procesos. El cálculo condicionado es 8,4; con D3=3 es 8,0.
5. Añadir las fotos reales con los nombres indicados en `hojas_campo/README.md`.
6. Revisar la declaración de uso de IA para que describa fielmente el proceso seguido. El borrador contiene propuestas de redacción generadas con IA, no una transcripción de evidencias manuscritas verificadas.
7. Sustituir fecha y URL en `datos.tex` y compilar de nuevo.
8. Comprobar que el repositorio es público y accesible sin iniciar sesión. Subir al SGA solamente `caratula_sga.pdf`; el informe completo queda en el repositorio.

La guía establece cierre a las 23:59 del día de la sesión. La fecha de esa sesión todavía no está confirmada en este borrador.

## Actualizacion de datos y plantilla en VS Code

Sesion confirmada: 26 de noviembre de 2026. Equipo propio: LPQZ, tema RMI; excluirlo de la coevaluacion. Abrir GA-EXP-02.code-workspace y compilar con Ctrl+Shift+B. Tambien se incluye compilar.ps1.

La carpeta plantilla/ contiene una version vacia de seis temas, con RMI excluido, para completar personalmente a partir de las hojas manuscritas. Consultar plantilla/README.md para los requisitos y la calculadora de nota. El borrador anterior de la raiz se conserva sin validar ni cambiar sus evaluaciones. La caratula ya tiene la fecha confirmada y URL publica. El cierre indicado para esa sesion fue el 26 de noviembre a las 23:59; esta preparacion no acredita una entrega dentro del plazo.

