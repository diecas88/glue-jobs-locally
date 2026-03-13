import sys
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame
from pyspark.sql import Row

# 1. Inicializar el contexto de Glue y Spark
print("Starting Glue...")
sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# 2. Crear datos de prueba (Simulando una tabla)
data = [
    Row(nombre="Diego", ciudad="Bucaramanga", cargo="Data Engineer"),
    Row(nombre="Juan", ciudad="Bogotá", cargo="Analista"),
    Row(nombre="Marta", ciudad="Medellín", cargo="Arquitecta")
]

# 3. Convertir a DataFrame de Spark y luego a DynamicFrame de Glue
df_spark = spark.createDataFrame(data)
dynamic_frame = DynamicFrame.fromDF(df_spark, glueContext, "dynamic_frame")

print("\n--- Datos Originales en Glue ---")
dynamic_frame.show()

# 4. Una transformación rápida (Pasar todo a mayúsculas)
print("\n--- Transformando datos... ---")
df_final = df_spark.selectExpr("upper(nombre) as NOMBRE", "upper(ciudad) as CIUDAD")

# 5. Mostrar resultado final
df_final.show()

print("working ok")