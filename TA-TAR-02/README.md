# Universidad Técnica Estatal de Quevedo

**Facultad de Ciencias de la Computación**  
**Carrera de Ingeniería de Software**  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Nivel:** Cuarto nivel — Paralelo A  
**Docente:** Gleiston Cicerón Guerrero Ulloa, PhD  
**Estudiante:** Alvia Villegas Erick Adalberto  
**Modalidad:** Individual

# TA-TAR-02 — SUM

## Priorización de requisitos con MoSCoW, Kano y votación ponderada

Este repositorio contiene los documentos, datos y evidencias de la actividad **TA-TAR-02 — SUM**, cuyo propósito es analizar y priorizar los requisitos de un **Sistema de Reservas y Check-in para un Hostal Turístico**. El trabajo considera **20 requisitos** (12 funcionales y 8 de calidad o restricciones), con el objetivo de proponer un conjunto fundamentado para la primera versión del sistema (V1).

El análisis se desarrolla mediante tres técnicas complementarias:

- **MoSCoW:** clasificación de los requisitos en *Must*, *Should*, *Could* y *Won't*, considerando el esfuerzo estimado y la restricción del 60 % para los *Must*.
- **Modelo Kano:** análisis de respuestas del cuestionario para identificar cómo determinadas funcionalidades influyen en la satisfacción de los usuarios.
- **Votación ponderada:** distribución de 100 puntos por participante entre los requisitos, seguida del cálculo de puntuaciones acumuladas y su orden de prioridad.

Además, el informe compara los resultados de los métodos, calcula la **correlación de rangos de Spearman** entre MoSCoW y la votación ponderada, y justifica los requisitos incluidos y aplazados para V1.

## Estructura del repositorio

```text
TA-TAR-02-SUM/
├── Datos/
│   └── ...                # Respuestas y cálculos en CSV
├── Evidencias/
│   └── MANIFIESTO.md      # Registro codificado de participantes, sin datos personales
├── Readme.md              # Descripción e instrucciones del repositorio
├── main.tex               # Código fuente del informe en LaTeX
├── referencias.bib        # Referencias bibliográficas para BibTeX
└── main.pdf               # Informe final compilado
```

Los archivos de `Datos/` permiten revisar los resultados y cálculos, mientras que `Evidencias/` documenta la participación mediante identificadores anónimos, sin divulgar información personal.

## Requisitos de compilación

- Una distribución LaTeX instalada, como **MiKTeX**.
- **pdfLaTeX** y **BibTeX** disponibles desde la consola.
- El estilo bibliográfico `IEEEtran`, utilizado para generar las referencias en formato IEEE.

Los archivos `main.tex` y `referencias.bib` deben permanecer en el mismo directorio.

## Compilación con MiKTeX

Abrir PowerShell o CMD en la carpeta donde se encuentran los archivos fuente y ejecutar, en este orden:

```powershell
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

**Explicación de la secuencia:**

1. El primer `pdflatex main.tex` genera los archivos auxiliares y registra las citas del documento.
2. `bibtex main` procesa las referencias definidas en `referencias.bib` y genera la bibliografía.
3. El segundo `pdflatex main.tex` incorpora la bibliografía y actualiza las citas.
4. El tercer `pdflatex main.tex` termina de resolver referencias cruzadas, numeración y posibles avisos de referencias pendientes.

El documento resultante se genera como **`main.pdf`**. En el comando `bibtex main` no debe escribirse la extensión `.tex`.

## Bibliografía y trazabilidad

Las referencias se almacenan de forma independiente en `referencias.bib` y se incorporan desde `main.tex` mediante BibTeX y el estilo `IEEEtran`. Los resultados de los instrumentos y las decisiones de priorización se presentan en el informe; el manifiesto mantiene un registro anónimo de participantes.

---

**Quevedo, Los Ríos, Ecuador — 2026**
