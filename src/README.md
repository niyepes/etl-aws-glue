# AWS ETL Pipeline

Este proyecto despliega una infraestructura completa de ETL serverless en AWS.

## Arquitectura

1. **S3 Raw:** Recepción de archivos CSV.
2. **Lambda:** Trigger automático al subir archivo. Limpia datos y mueve a S3 Processed.
3. **S3 Processed:** Almacena datos limpios.
4. **Glue Crawler:** Escanea S3 Processed y actualiza el Catálogo de Datos.
5. **Glue Job:** Transforma los datos y los guarda en S3 Final.
6. **S3 Final:** Origen de datos para Amazon QuickSight.

## Requisitos

* Terraform instalado (v1.0+)
* AWS CLI configurado con credenciales

## Instrucciones de Despliegue

### 1. Configuración de Secretos

Crea un archivo llamado `terraform.tfvars` en la raíz (este archivo está ignorado por git para seguridad). Agrega el siguiente contenido modificando los valores:

```hcl
aws_region            = "us-east-1"
project_prefix        = "mi-etl-demo"
bucket_raw_name       = "nombre-unico-raw-bucket"
bucket_processed_name = "nombre-unico-processed-bucket"
bucket_final_name     = "nombre-unico-final-bucket"