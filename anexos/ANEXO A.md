# ANEXO A. DICCIONARIO DE DATOS DEL DATASET DSS-FUNDACIÓN

## A.1 Introducción

El presente anexo contiene el diccionario de datos correspondiente al dataset sintético longitudinal **DSS-Fundación**, desarrollado como parte del Sistema Inteligente de Apoyo a la Toma de Decisiones para la priorización social de niños con cáncer y sus familias.

El objetivo del diccionario de datos es describir las variables utilizadas durante el proceso de entrenamiento y evaluación de los modelos de aprendizaje automático, indicando su tipo de dato, descripción y función dentro del modelo predictivo.

El conjunto de datos fue construido considerando las principales variables identificadas durante el análisis del dominio realizado en la Fundación Alianza de Vida (FUNAVID), buscando representar las características sociales, familiares y asistenciales de la población beneficiaria.

---

# A.2 Diccionario de variables

| Variable                  | Tipo de dato | Descripción                                             | Rol               |
| ------------------------- | ------------ | ------------------------------------------------------- | ----------------- |
| id_beneficiario           | Entero       | Identificador único del beneficiario                    | Identificación    |
| edad                      | Entero       | Edad del beneficiario en años                           | Predictora        |
| sexo                      | Categórica   | Sexo del beneficiario                                   | Predictora        |
| diagnostico               | Categórica   | Tipo de cáncer diagnosticado                            | Predictora        |
| n_seguimientos            | Entero       | Número de seguimientos realizados                       | Predictora        |
| n_remisiones              | Entero       | Número de remisiones efectuadas                         | Predictora        |
| nivel_afectacion_promedio | Decimal      | Nivel promedio de afectación social                     | Predictora        |
| n_trabajo_social          | Entero       | Intervenciones realizadas por Trabajo Social            | Predictora        |
| n_psicologia              | Entero       | Intervenciones psicológicas realizadas                  | Predictora        |
| n_talleres                | Entero       | Número de talleres desarrollados                        | Predictora        |
| n_orientacion_familiar    | Entero       | Actividades de orientación familiar                     | Predictora        |
| n_mercados                | Entero       | Mercados entregados                                     | Predictora        |
| n_alimentos_nutricionales | Entero       | Ayudas nutricionales entregadas                         | Predictora        |
| n_aseo                    | Entero       | Kits de aseo suministrados                              | Predictora        |
| n_ropa                    | Entero       | Entrega de ropa al beneficiario                         | Predictora        |
| frecuencia_ayudas         | Decimal      | Frecuencia promedio de ayudas recibidas                 | Predictora        |
| n_eventos_criticos        | Entero       | Número de eventos críticos registrados                  | Predictora        |
| impacto_total             | Decimal      | Puntaje acumulado de impacto social                     | Predictora        |
| nivel_prioridad           | Categórica   | Nivel de prioridad social (Baja, Media, Alta o Crítica) | Variable objetivo |

---

# A.3 Variable objetivo

La variable **nivel_prioridad** corresponde a la clase objetivo utilizada durante el entrenamiento de los modelos de aprendizaje automático.

Esta variable fue construida a partir del Índice de Vulnerabilidad y Priorización Social (IVPS) y clasifica cada registro en uno de los siguientes niveles:

| Nivel   | Descripción                                                                  |
| ------- | ---------------------------------------------------------------------------- |
| Baja    | Beneficiarios con baja vulnerabilidad social.                                |
| Media   | Beneficiarios con vulnerabilidad moderada.                                   |
| Alta    | Beneficiarios que requieren atención prioritaria.                            |
| Crítica | Beneficiarios con alta vulnerabilidad y necesidad de intervención inmediata. |

---

# A.4 Clasificación de las variables

Las variables utilizadas pueden agruparse en las siguientes categorías:

### Información demográfica

* Edad
* Sexo
* Diagnóstico

### Seguimiento institucional

* Número de seguimientos
* Número de remisiones

### Intervenciones profesionales

* Trabajo Social
* Psicología
* Talleres
* Orientación Familiar

### Ayudas suministradas

* Mercados
* Alimentos nutricionales
* Kits de aseo
* Ropa

### Indicadores sociales

* Frecuencia de ayudas
* Eventos críticos
* Impacto total

### Variable objetivo

* Nivel de prioridad social

---

# A.5 Observaciones

El dataset DSS-Fundación fue construido con fines académicos y de investigación, utilizando información sintética basada en las características generales de la población atendida por la Fundación Alianza de Vida (FUNAVID).

La estructura definida permite que, en futuras etapas del proyecto, las variables puedan ser alimentadas con información proveniente de una base de datos PostgreSQL, posibilitando el entrenamiento continuo de modelos de aprendizaje automático utilizando datos reales generados durante la operación de la fundación.
