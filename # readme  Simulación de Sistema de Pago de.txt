# Simulación de Sistema de Pago de Parqueaderos - Centro Comercial Supercentro

## Descripción

Este proyecto desarrolla una simulación de eventos discretos para analizar el sistema de pago de parqueaderos del Centro Comercial Supercentro. El objetivo es evaluar si la cantidad actual de tres cajeros por punto de salida es suficiente para atender la demanda de usuarios o si es necesario aumentar la capacidad del sistema.

La simulación considera diferentes tipos de usuarios con tiempos de llegada y servicio distribuidos exponencialmente, modelando cada cajero como una cola M/M/1 independiente.

## Objetivos

* Simular el comportamiento del sistema de pago de parqueaderos.
* Identificar el estado estable del modelo mediante el método de medias acumuladas.
* Calcular estadísticas de desempeño de los cajeros.
* Determinar el cajero con mayor y menor tiempo promedio de atención.
* Analizar la distribución de usuarios por tipo.
* Evaluar si la capacidad actual del sistema es adecuada.
* Proponer estrategias de mejora basadas en los resultados obtenidos.

## Características del Modelo

### Tipos de usuarios

| Tipo de Usuario | Porcentaje | Tiempo Medio de Servicio | Tiempo Medio Entre Llegadas |
| --------------- | ---------- | ------------------------ | --------------------------- |
| Rápido          | 25%        | 1 min                    | 3 min                       |
| Normal          | 20%        | 3 min                    | 3 min                       |
| Lento           | 27.5%      | 4 min                    | 5 min                       |
| Muy Lento       | 27.5%      | 6 min                    | 7 min                       |

### Configuración

* 3 cajeros independientes.
* Modelo de colas M/M/1.
* Distribuciones exponenciales para llegadas y servicios.
* Sin cambio de fila.
* Sin deserción de usuarios.

## Herramientas Utilizadas

* Python 3
* NumPy
* Pandas
* Matplotlib

## Estructura del Proyecto

```text
proyecto-parqueadero/
│
├── datos/
├── resultados/
├── graficas/
├── simulacion.py
├── analisis.py
├── informe.pdf
└── README.md
```

## Metodología

1. Generación aleatoria de usuarios según las probabilidades establecidas.
2. Asignación de usuarios a uno de los tres cajeros.
3. Simulación de tiempos de llegada y servicio mediante distribuciones exponenciales.
4. Identificación del estado estable utilizando medias acumuladas.
5. Eliminación del período transitorio.
6. Obtención de estadísticas de desempeño.
7. Análisis de resultados y propuesta de mejoras.

## Resultados Esperados

* Tiempo promedio de atención por cajero.
* Número promedio de usuarios por tipo.
* Gráfica de convergencia al estado estable.
* Comparación antes y después de eliminar el estado transitorio.
* Recomendación sobre la necesidad de instalar más cajeros.

## Ejecución

Instalar dependencias:

```bash
pip install numpy pandas matplotlib
```

Ejecutar la simulación:

```bash
python simulacion.py
```

## Conclusiones

Los resultados permitirán evaluar el desempeño del sistema actual y respaldar la toma de decisiones respecto a la capacidad instalada en los puntos de pago del parqueadero.

## Autor

juan daniel pulgarin 

## Licencia

Proyecto desarrollado con fines académicos.
