# Base de datos en el Catálogo de Glue
resource "aws_glue_catalog_database" "etl_db" {
  name = "${var.project_prefix}_database"
}

# Crawler para leer los datos procesados
resource "aws_glue_crawler" "crawler" {
  database_name = aws_glue_catalog_database.etl_db.name
  name          = "${var.project_prefix}_crawler"
  role          = aws_iam_role.glue_role.arn

  s3_target {
    path = "s3://${aws_s3_bucket.processed.bucket}"
  }
}

# Glue Job (ETL)
resource "aws_glue_job" "etl_job" {
  name     = "${var.project_prefix}_job"
  role_arn = aws_iam_role.glue_role.arn
  glue_version = "4.0"

  command {
    script_location = "s3://${aws_s3_bucket.scripts.bucket}/glue_script.py"
    python_version  = "3"
  }

  default_arguments = {
    "--job-language" = "python"
    "--final_bucket" = aws_s3_bucket.final.bucket
    "--database_name" = aws_glue_catalog_database.etl_db.name
    # Nota: El nombre de la tabla depende de cómo el crawler nombre la carpeta. 
    # Usualmente es el nombre del bucket, guiones reemplazados por guiones bajos.
    "--table_name"    = replace(aws_s3_bucket.processed.bucket, "-", "_")
  }
}