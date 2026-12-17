# MANIFIESTO DE PARTICIPACIÓN — TA-TAR-02

**Proyecto:** Sistema de Reservas y Check-in para un Hostal Turístico  
**Actividad:** Priorización de requisitos con MoSCoW, Kano y votación ponderada  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)

## Registro anonimizado

| Técnica | Códigos | Registros | Evidencia |
|---|---|---:|---|
| Cuestionario Kano | K-01 a K-06 | 6 | `../datos/kano_respuestas_anonimizadas.csv`, `../datos/kano_calculo_individual.csv` |
| Votación ponderada | P-01 a P-03 | 3 | `../datos/votacion_ponderada.csv` |
| **Total** | | **9 participantes distintos** | |

Los seis códigos K corresponden, en orden, a los seis registros del CSV original. Los tres códigos P corresponden a tres personas adicionales, según la confirmación del responsable de la actividad. Cada participante P distribuyó exactamente 100 puntos entre los 20 requisitos, para un total de 300 puntos.

## Alcance y trazabilidad

- El cuestionario Kano abarca 8 requisitos y contiene respuestas funcionales y disfuncionales de cada uno.
- La votación ponderada abarca los 20 requisitos; las columnas P-01, P-02 y P-03 proceden de las puntuaciones confirmadas por el responsable de la actividad.
- Los datos de Kano permiten generar clasificaciones M, O, A, I, R y Q. Las categorías se calculan con la matriz Kano estándar, manteniendo empates y respuestas cuestionables.
- Spearman compara los 20 rangos MoSCoW con los 20 rangos de la votación. Se utilizan rangos promedio para empates.
- Las categorías Kano **no son un ranking general** de los 20 requisitos, porque solamente 8 se sometieron al cuestionario.

## Protección de datos

No se incorporan nombres, cédulas, correos, teléfonos, direcciones ni identificadores directos. El archivo `kano_respuestas_anonimizadas.csv` omite las marcas temporales exactas para reducir datos potencialmente identificables. El archivo `kano_respuestas_original.csv` conserva la exportación original, incluida la marca temporal: **antes de publicar el repositorio, considerar mantener el original en privado** y subir solamente la versión anonimizada. Los códigos se usan únicamente para trazabilidad académica.

## Integridad y procedencia

El archivo original de Kano fue facilitado mediante exportación CSV. Los resultados de P-01 a P-03 fueron confirmados por el responsable de la actividad como votos reales coincidentes con la matriz del informe; no se adjuntan formularios individuales originales de votación. Esta limitación se deja explícita para no atribuir evidencia que no está archivada.
