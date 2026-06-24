# DSS-Fundación

## Sistema Inteligente de Apoyo a la Toma de Decisiones para la Priorización Social de Niños con Cáncer y sus Familias

---

## Descripción

Este repositorio contiene el desarrollo del proyecto **DSS-Fundación**, un Sistema Inteligente de Apoyo a la Toma de Decisiones (Decision Support System - DSS) basado en Inteligencia Artificial, diseñado para apoyar los procesos de priorización social de niños con cáncer y sus familias atendidos por la Fundación Alianza de Vida (FUNAVID).

El proyecto fue desarrollado como parte del **Trabajo Fin de Estudios** y de la **Memoria Final de Prácticas** del **Máster Universitario en Inteligencia Artificial** de la **Universidad Internacional de La Rioja (UNIR)**.

---

# Objetivos del proyecto

El sistema tiene como propósito:

* Analizar información histórica de los beneficiarios.
* Construir un dataset orientado al entrenamiento de modelos predictivos.
* Comparar diferentes algoritmos de Machine Learning.
* Seleccionar el modelo con mejor desempeño.
* Apoyar la priorización social mediante Inteligencia Artificial.
* Definir una arquitectura de datos preparada para el entrenamiento futuro con información real.

---

# Tecnologías utilizadas

* Python 3.x
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Matplotlib
* Seaborn
* PostgreSQL
* Git
* GitHub
* Visual Studio Code

---

# Estructura del proyecto

```text
DSS-Fundacion
│
├── anexos/
├── database/
├── dataset/
├── docs/
├── figures/
├── models/
├── notebooks/
├── reports/
├── src/
├── requirements.txt
└── README.md
```

---

# Contenido del repositorio

## dataset/

Contiene el dataset DSS-Fundación y los archivos generados durante el proceso de preparación de datos.

---

## src/

Incluye los scripts desarrollados para:

* Generación del dataset.
* Preparación de datos.
* Entrenamiento de modelos.
* Evaluación experimental.
* Interpretación del modelo.

---

## models/

Modelos entrenados utilizados durante la investigación.

Ejemplo:

* XGBoost
* Random Forest
* Decision Tree
* Logistic Regression

---

## database/

Contiene la propuesta de implementación de la base de datos PostgreSQL.

Incluye:

* Modelo entidad-relación.
* Scripts SQL.
* Relaciones entre tablas.
* Modelo físico.

Esta estructura permitirá incorporar información real de la fundación para el reentrenamiento periódico de los modelos de Inteligencia Artificial.

---

## reports/

Resultados obtenidos durante la investigación.

Incluye:

* Figuras.
* Tablas.
* Métricas.
* Resultados experimentales.

---

## anexos/

Documentación técnica complementaria.

* Anexo A. Diccionario de datos.
* Anexo B. Modelo entidad-relación.
* Anexo C. Base de datos PostgreSQL.
* Anexo D. Scripts Python.
* Anexo E. Resultados completos.
* Anexo F. Documentación del repositorio.

---

## docs/

Documentación del proyecto.

* Trabajo Fin de Estudios.
* Memoria Final de Prácticas.
* Manual técnico.
* Manual de usuario.

---

# Modelos evaluados

Durante el desarrollo del proyecto fueron evaluados los siguientes modelos de clasificación:

* Decision Tree
* Logistic Regression
* Random Forest
* XGBoost

El modelo **XGBoost** obtuvo el mejor desempeño experimental y fue seleccionado para su futura integración dentro del Sistema Inteligente DSS-Fundación.

---

# Próximas fases del proyecto

La presente investigación constituye la primera etapa del desarrollo del DSS-Fundación.

Las siguientes fases contemplan:

* Implementación de la base de datos PostgreSQL.
* Desarrollo del backend utilizando Node.js y Express.
* Desarrollo del frontend web.
* Captura de información real de beneficiarios.
* Entrenamiento continuo del modelo con datos históricos.
* Implementación de un motor de recomendaciones basado en Inteligencia Artificial.

---

# Resultados esperados

La implementación completa del sistema permitirá:

* Mejorar la priorización social.
* Optimizar la asignación de recursos.
* Facilitar la toma de decisiones.
* Disponer de modelos entrenados con datos reales.
* Generar recomendaciones inteligentes para los profesionales de la fundación.

---

# Autor

Fernando Gallego

Máster Universitario en Inteligencia Artificial

Universidad Internacional de La Rioja (UNIR)

2026

---

# Licencia

Este repositorio tiene fines académicos y de investigación.

El código desarrollado forma parte del Trabajo Fin de Estudios y de la Memoria Final de Prácticas del Máster Universitario en Inteligencia Artificial de la Universidad Internacional de La Rioja (UNIR).
