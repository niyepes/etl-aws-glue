import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# Obtener argumentos pasados desde Terraform
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'final_bucket', 'database_name', 'table_name'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# 1. Leer desde el Data Catalog (creado por el Crawler)
datasource0 = glueContext.create_dynamic_frame.from_catalog(
    database = args['database_name'], 
    table_name = args['table_name'], 
    transformation_ctx = "datasource0"
)

# 2. Transformación simple (Change Schema - Ejemplo automático)
# Aquí puedes usar ApplyMapping para renombrar columnas o cambiar tipos
applymapping1 = ApplyMapping.apply(
    frame = datasource0, 
    mappings = [
        # Ejemplo: ("columna_origen", "string", "columna_destino", "int")
        # Si no pones mappings, copia todo tal cual.
    ], 
    transformation_ctx = "applymapping1"
)

# 3. Escribir en el Bucket Final
s3_target = "s3://" + args['final_bucket'] + "/output/"

datasink2 = glueContext.write_dynamic_frame.from_options(
    frame = applymapping1, 
    connection_type = "s3", 
    connection_options = {"path": s3_target}, 
    format = "csv", 
    transformation_ctx = "datasink2"
)

job.commit()