import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==================================================
# CONFIGURACIÓN
# ==================================================

np.random.seed(42)

NUM_CLIENTES = 10000

# Probabilidades de usuarios
TIPOS = ["Rapido", "Normal", "Lento", "Muy Lento"]
PROBABILIDADES = [0.25, 0.20, 0.275, 0.275]

# Medias de llegada (min)
MEDIA_LLEGADA = {
    "Rapido": 3,
    "Normal": 3,
    "Lento": 5,
    "Muy Lento": 7
}

# Medias de servicio (min)
MEDIA_SERVICIO = {
    "Rapido": 1,
    "Normal": 3,
    "Lento": 4,
    "Muy Lento": 6
}

NUM_CAJEROS = 3

# ==================================================
# GENERACIÓN DE CLIENTES
# ==================================================

datos = []

for cliente in range(NUM_CLIENTES):

    tipo = np.random.choice(
        TIPOS,
        p=PROBABILIDADES
    )

    tiempo_llegada = np.random.exponential(
        MEDIA_LLEGADA[tipo]
    )

    tiempo_servicio = np.random.exponential(
        MEDIA_SERVICIO[tipo]
    )

    cajero = np.random.randint(1, NUM_CAJEROS + 1)

    datos.append([
        cliente + 1,
        tipo,
        tiempo_llegada,
        tiempo_servicio,
        cajero
    ])

df = pd.DataFrame(
    datos,
    columns=[
        "Cliente",
        "Tipo",
        "Tiempo_Llegada",
        "Tiempo_Servicio",
        "Cajero"
    ]
)

# ==================================================
# ESTADO ESTABLE (MEDIA ACUMULADA)
# ==================================================

df["Media_Acumulada"] = (
    df["Tiempo_Servicio"]
    .expanding()
    .mean()
)

# ==================================================
# GRAFICA 1 - DETECCION DEL ESTADO ESTABLE
# ==================================================

plt.figure(figsize=(12,6))
plt.plot(
    df["Cliente"],
    df["Media_Acumulada"],
    color="blue"
)

plt.title("Detección del Estado Estable")
plt.xlabel("Número de clientes")
plt.ylabel("Media acumulada del tiempo de servicio")
plt.grid(True)

plt.savefig(
    "01_estado_estable.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# ELIMINAR TRANSITORIO
# ==================================================

WARMUP = 1500

df_estable = df.iloc[WARMUP:].copy()

# ==================================================
# NUEVA MEDIA ACUMULADA
# ==================================================

df_estable["Media_Acumulada_Estable"] = (
    df_estable["Tiempo_Servicio"]
    .expanding()
    .mean()
)

# ==================================================
# GRAFICA 2 - ANTES Y DESPUES
# ==================================================

plt.figure(figsize=(12,6))

plt.plot(
    df["Cliente"],
    df["Media_Acumulada"],
    label="Con estado transitorio",
    alpha=0.7
)

plt.plot(
    df_estable["Cliente"],
    df_estable["Media_Acumulada_Estable"],
    label="Sin estado transitorio",
    linewidth=2
)

plt.title("Comparación Antes y Después del Warm-Up")
plt.xlabel("Clientes")
plt.ylabel("Media acumulada")
plt.legend()
plt.grid(True)

plt.savefig(
    "02_antes_despues.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# ESTADISTICAS POR CAJERO
# ==================================================

estadisticas_cajero = (
    df_estable
    .groupby("Cajero")
    ["Tiempo_Servicio"]
    .mean()
)

print("\n===================================")
print("PROMEDIO DE ATENCION POR CAJERO")
print("===================================\n")
print(estadisticas_cajero)

cajero_menor = estadisticas_cajero.idxmin()
cajero_mayor = estadisticas_cajero.idxmax()

print("\nCajero con MENOR tiempo promedio:")
print(f"Cajero {cajero_menor}")

print("\nCajero con MAYOR tiempo promedio:")
print(f"Cajero {cajero_mayor}")

# ==================================================
# PROMEDIO DE USUARIOS POR TIPO
# ==================================================

usuarios_tipo = (
    df_estable["Tipo"]
    .value_counts()
)

porcentaje_tipo = (
    df_estable["Tipo"]
    .value_counts(normalize=True)
    * 100
)

print("\n===================================")
print("USUARIOS POR TIPO")
print("===================================\n")
print(usuarios_tipo)

print("\n===================================")
print("PORCENTAJES")
print("===================================\n")
print(porcentaje_tipo)

# ==================================================
# GRAFICA DE USUARIOS
# ==================================================

plt.figure(figsize=(8,5))

usuarios_tipo.plot(
    kind="bar",
    color=["green","blue","orange","red"]
)

plt.title("Cantidad de Usuarios por Tipo")
plt.ylabel("Número de usuarios")
plt.grid(axis="y")

plt.savefig(
    "03_usuarios_por_tipo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# VERIFICACION DEL MODELO
# ==================================================

plt.figure(figsize=(10,5))

plt.hist(
    df_estable["Tiempo_Servicio"],
    bins=50,
    color="skyblue",
    edgecolor="black"
)

plt.title("Distribución de Tiempos de Servicio")
plt.xlabel("Tiempo")
plt.ylabel("Frecuencia")
plt.grid(True)

plt.savefig(
    "04_verificacion.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# VALIDACION
# ==================================================

media_teorica = (
    0.25 * 1
    + 0.20 * 3
    + 0.275 * 4
    + 0.275 * 6
)

media_simulada = (
    df_estable["Tiempo_Servicio"]
    .mean()
)

print("\n===================================")
print("VALIDACION")
print("===================================\n")

print(f"Media Teórica  : {media_teorica:.4f}")
print(f"Media Simulada : {media_simulada:.4f}")

# ==================================================
# CRITERIO DE DECISION
# ==================================================

print("\n===================================")
print("ANALISIS")
print("===================================\n")

if media_simulada < 4:
    print(
        "La capacidad actual de 3 cajeros parece suficiente "
        "para atender la demanda observada."
    )
else:
    print(
        "Se recomienda evaluar la instalación de un "
        "cuarto cajero o una fila única."
    )

# ==================================================
# EXPORTAR RESULTADOS
# ==================================================

df_estable.to_csv(
    "resultados_parqueadero.csv",
    index=False
)

print("\nArchivo exportado:")
print("resultados_parqueadero.csv")

print("\nProceso finalizado correctamente.")