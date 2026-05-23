
# Análisis de Ventas de una Pequeña Empresa

## Trabajo Práctico N.º 2 — Organización Empresarial
**Universidad Tecnológica Nacional — Tecnicatura Universitaria en Programación (TUP)**
**Modalidad a Distancia | Comisión 19 | Año 2026**

---

## Integrantes

| Nombre | Rol | Responsabilidad |
|--------|-----|-----------------|
| Christian Herrero | P1 — Líder y Organizador | Creación del repositorio, estructura de carpetas y documentación |
| Claudio Legrand | P2 — Desarrollador Técnico | Desarrollo del script de análisis y generación de resultados |
| Christian Herrero + Claudio Legrand | P3 — Revisores y QA | Revisión por pares, corrección de errores, Pull Request y merge final |

---

## Escenario Elegido

**Escenario B — Análisis de Ventas de una Pequeña Empresa**

El proyecto analiza un conjunto de datos de ventas para generar 
indicadores que permitan interpretar el desempeño de la empresa.

---

## Dataset Utilizado

- **Archivo:** `sales_sample_2024.csv`
- **Fuente:** Dataset de ventas simuladas
- **Formato:** CSV
- **Contenido:** Registros diarios de ventas con fecha y volumen
- **Ubicación:** `/datos/sales_sample_2024.csv`

---

## Análisis Realizado

| Indicador | Resultado |
|-----------|-----------|
| Ventas totales del período | 1,812,114 unidades |
| Día con mayor volumen | 20/03/2024 |
| Mes con mayor volumen | Septiembre 2024 |

---

## Estructura del Repositorio
Analisis_de_ventas_peque-a_empresa/
│
├── datos/
│   └── sales_sample_2024.csv
│
├── scripts/
│   └── analisis_ventas.py
│
├── resultados/
│   ├── grafico_ventas.png
│   └── reporte_ventas.txt
│
├── README.md
└── .gitignore
---

## Instrucciones para Ejecutar

1. Clonar el repositorio:

git clone https://github.com/christianherrero98/Analisis_de_ventas_peque-a_empresa.git


2. Abrir Google Colab: https://colab.research.google.com

3. Ejecutar el script:

!python scripts/analisis_ventas.py


4. Los resultados se guardan en `/resultados`

---

## Herramientas Utilizadas

| Herramienta | Uso |
|-------------|-----|
| Git + GitHub | Control de versiones |
| Google Colab | Entorno de desarrollo |
| Jira | Planificación de tareas |
| Python + pandas | Análisis de datos |
| matplotlib | Generación de gráficos |

---

## Revisión y Control de Calidad

Durante la revisión (P3) se detectó y corrigió el uso incorrecto
del símbolo $ en los indicadores. El dataset representa unidades
vendidas y no valores monetarios.

---

## Fecha de Entrega

28 de mayo de 2026

---

