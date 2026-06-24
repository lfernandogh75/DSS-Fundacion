# ANEXO C. DEFINICIÓN DE ENTIDADES Y ESTRUCTURA DE LA BASE DE DATOS PARA EL ENTRENAMIENTO CON DATOS REALES

## C.1 Introducción

Uno de los principales resultados obtenidos durante el desarrollo del proyecto consistió en la definición de una arquitectura de base de datos orientada a la implementación futura del Sistema Inteligente de Apoyo a la Toma de Decisiones DSS-Fundación.

La estructura propuesta fue diseñada utilizando un modelo relacional compatible con PostgreSQL y tiene como propósito permitir el almacenamiento de información histórica generada durante los procesos de acompañamiento desarrollados por la Fundación Alianza de Vida (FUNAVID).

El diseño contempla la captura de información clínica, social y asistencial de los beneficiarios, permitiendo consolidar un repositorio de datos que sirva como base para el entrenamiento, actualización y mejora continua de modelos de aprendizaje automático.

---

# C.2 Objetivos de la estructura de datos

La arquitectura propuesta permitirá:

* Registrar información completa de los beneficiarios.
* Gestionar el historial de acompañamiento social.
* Registrar las intervenciones realizadas por los diferentes profesionales.
* Almacenar las ayudas suministradas por la fundación.
* Registrar eventos críticos asociados a cada beneficiario.
* Calcular indicadores sociales utilizados por el modelo predictivo.
* Almacenar las predicciones realizadas por el Sistema Inteligente.
* Registrar las recomendaciones emitidas por el DSS.
* Facilitar el entrenamiento continuo de modelos de Inteligencia Artificial utilizando información real.

---

# C.3 Entidades principales

La estructura propuesta está conformada por las siguientes entidades:

| Entidad           | Propósito                                                                    |
| ----------------- | ---------------------------------------------------------------------------- |
| Beneficiarios     | Información general de los niños beneficiarios.                              |
| Acudientes        | Información de padres o cuidadores.                                          |
| Diagnósticos      | Información relacionada con el diagnóstico médico.                           |
| Seguimientos      | Registro histórico de visitas y acompañamientos.                             |
| Intervenciones    | Actividades realizadas por Trabajo Social, Psicología y otros profesionales. |
| Ayudas            | Registro de ayudas humanitarias entregadas.                                  |
| Eventos_Críticos  | Situaciones relevantes que afectan la vulnerabilidad del beneficiario.       |
| Valoración_Social | Consolidación de variables utilizadas para el cálculo del IVPS.              |
| Predicciones      | Resultados generados por el modelo de Inteligencia Artificial.               |
| Recomendaciones   | Acciones sugeridas por el Sistema Inteligente.                               |
| Usuarios          | Gestión de acceso y perfiles del sistema.                                    |

---

# C.4 Variables utilizadas para el entrenamiento del modelo

La entidad **Valoración_Social** concentra las variables utilizadas durante el entrenamiento de los modelos de aprendizaje automático.

Entre las principales variables se encuentran:

* Edad.
* Sexo.
* Diagnóstico.
* Número de seguimientos.
* Número de remisiones.
* Nivel promedio de afectación.
* Número de intervenciones de Trabajo Social.
* Número de intervenciones psicológicas.
* Número de talleres.
* Número de orientaciones familiares.
* Cantidad de ayudas alimentarias.
* Cantidad de ayudas nutricionales.
* Cantidad de kits de aseo.
* Cantidad de ayudas en ropa.
* Frecuencia de ayudas.
* Número de eventos críticos.
* Impacto social acumulado.
* Índice de Vulnerabilidad y Priorización Social (IVPS).
* Nivel de prioridad social.

Estas variables constituyen la base para el entrenamiento de los modelos de clasificación y permiten generar predicciones orientadas a apoyar los procesos de priorización social.

---

# C.5 Flujo de captura de información

La arquitectura propuesta contempla el siguiente flujo de información:

1. Registro del beneficiario.
2. Registro del acudiente.
3. Registro del diagnóstico.
4. Registro de seguimientos.
5. Registro de intervenciones.
6. Registro de ayudas suministradas.
7. Registro de eventos críticos.
8. Cálculo automático de indicadores sociales.
9. Generación de la valoración social.
10. Predicción mediante el modelo de Inteligencia Artificial.
11. Generación de recomendaciones para el profesional.

---

# C.6 Beneficios de la arquitectura propuesta

La implementación de esta estructura permitirá a la Fundación Alianza de Vida (FUNAVID):

* Centralizar la información institucional.
* Mejorar la calidad de los datos.
* Reducir la duplicidad de información.
* Disponer de información histórica estructurada.
* Facilitar el análisis de datos.
* Entrenar periódicamente nuevos modelos de Inteligencia Artificial.
* Mejorar progresivamente la capacidad predictiva del sistema.
* Favorecer la toma de decisiones basada en evidencia.

---

# C.7 Evolución futura del DSS-Fundación

La arquitectura propuesta constituye la base tecnológica para la evolución del Sistema Inteligente DSS-Fundación.

En futuras etapas del proyecto, la información registrada en PostgreSQL permitirá reemplazar el dataset sintético utilizado durante esta investigación por información histórica real generada por la operación diaria de la fundación.

Esta evolución favorecerá el reentrenamiento continuo de los modelos de aprendizaje automático, incrementando progresivamente su capacidad predictiva y mejorando la calidad de las recomendaciones generadas por el Sistema Inteligente de Apoyo a la Toma de Decisiones.
