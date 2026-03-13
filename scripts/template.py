import sys
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# 1. El corazón: Configura la comunicación con Spark
sc = SparkContext.getOrCreate()

# 2. El cerebro: El contexto de Glue que permite usar DynamicFrames
glueContext = GlueContext(sc)

# 3. La sesión de Spark: Para cuando quieras usar SQL puro
spark = glueContext.spark_session

# 4. El Job: Necesario para que AWS gestione el estado del proceso
job = Job(glueContext)
job.init("nombre_del_job", {}) # El nombre puede ser cualquiera

# --- AQUÍ VA TU LÓGICA (Lectura, Transformación, Escritura) ---

# 5. El cierre: Avisa a AWS que el trabajo terminó con éxito
job.commit()