# ANEXO B. MODELO ENTIDAD–RELACIÓN Y ESTRUCTURA DE LA BASE DE DATOS

## B.1 Introducción

Como parte de las actividades desarrolladas durante el proyecto, se diseñó una propuesta de arquitectura de base de datos orientada a la futura implementación del Sistema Inteligente de Apoyo a la Toma de Decisiones DSS-Fundación.

La arquitectura propuesta tiene como finalidad permitir el almacenamiento organizado de la información generada durante los procesos de acompañamiento desarrollados por la Fundación Alianza de Vida (FUNAVID), garantizando la disponibilidad de datos históricos que puedan ser utilizados posteriormente para el entrenamiento y actualización continua de modelos de Inteligencia Artificial.

El modelo fue diseñado siguiendo los principios de normalización de bases de datos relacionales y utilizando PostgreSQL como sistema gestor de bases de datos.

---

# B.2 Objetivos del modelo de datos

La estructura propuesta busca:

* Centralizar la información de los beneficiarios.
* Registrar el historial de acompañamiento.
* Almacenar las intervenciones realizadas.
* Gestionar las ayudas entregadas.
* Registrar eventos críticos.
* Calcular indicadores sociales.
* Almacenar predicciones generadas por el modelo.
* Registrar recomendaciones emitidas por el DSS.
* Facilitar el entrenamiento futuro con datos reales.

---

# B.3 Modelo entidad-relación

La Figura B.1 presenta el modelo entidad-relación propuesto para el Sistema Inteligente DSS-Fundación.

**Figura B.1. Modelo entidad-relación del Sistema DSS-Fundación.**

![](../figures/modeloer.png)


Fuente: Elaboración propia.

---

# B.4 Descripción de las entidades

La arquitectura propuesta está conformada por las siguientes entidades principales:

| Entidad           | Descripción                                                                  |
| ----------------- | ---------------------------------------------------------------------------- |
| Beneficiarios     | Información general del niño beneficiario.                                   |
| Acudientes        | Información del padre, madre o cuidador responsable.                         |
| Diagnósticos      | Información clínica del beneficiario.                                        |
| Seguimientos      | Registro de visitas y acompañamiento.                                        |
| Intervenciones    | Actividades realizadas por Trabajo Social, Psicología y demás profesionales. |
| Ayudas            | Registro de ayudas entregadas por la fundación.                              |
| Eventos_Críticos  | Situaciones relevantes que afectan la vulnerabilidad del beneficiario.       |
| Valoración_Social | Variables utilizadas para el cálculo del IVPS.                               |
| Predicciones      | Resultados generados por el modelo de Inteligencia Artificial.               |
| Recomendaciones   | Acciones sugeridas por el DSS.                                               |
| Usuarios          | Control de acceso al sistema.                                                |

---

# B.5 Relaciones principales

Las relaciones propuestas son:

* Un beneficiario puede tener varios acudientes.
* Un beneficiario puede tener varios diagnósticos.
* Un beneficiario puede tener múltiples seguimientos.
* Cada seguimiento puede contener varias intervenciones.
* Un beneficiario puede recibir múltiples ayudas.
* Un beneficiario puede registrar diferentes eventos críticos.
* Cada valoración social corresponde a un beneficiario.
* Cada predicción se encuentra asociada a una valoración social.
* Cada recomendación corresponde a una predicción generada por el sistema.

---

# B.6 Integración con el modelo de Inteligencia Artificial

La arquitectura propuesta fue diseñada para permitir que la información registrada diariamente por la fundación pueda ser utilizada posteriormente en procesos de entrenamiento y actualización de modelos de aprendizaje automático.

Las variables almacenadas en la entidad **Valoración_Social** corresponden a las características utilizadas durante el desarrollo del dataset DSS-Fundación y constituyen la principal fuente de información para el entrenamiento del modelo predictivo.

De esta manera, el sistema podrá evolucionar desde un modelo entrenado con datos sintéticos hacia un modelo basado en información histórica real, mejorando progresivamente su capacidad predictiva y su utilidad como herramienta de apoyo a la toma de decisiones.

---

# B.7 Escalabilidad de la solución

La arquitectura propuesta permite incorporar nuevos módulos sin afectar la estructura principal del sistema.

Entre las posibles ampliaciones futuras se encuentran:

* Gestión documental.
* Agenda de seguimientos.
* Historia clínica social.
* Módulo de donantes.
* Gestión de voluntarios.
* Indicadores institucionales.
* Dashboard gerencial.
* Reentrenamiento automático del modelo de Inteligencia Artificial.
* Motor de recomendaciones inteligentes.
