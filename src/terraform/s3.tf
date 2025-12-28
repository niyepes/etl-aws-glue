# 1. Bucket Raw
resource "aws_s3_bucket" "raw" {
  bucket = var.bucket_raw_name
  force_destroy = true # CUIDADO: Permite borrar el bucket aunque tenga datos al hacer destroy
}

# 2. Bucket Processed
resource "aws_s3_bucket" "processed" {
  bucket = var.bucket_processed_name
  force_destroy = true
}

# 3. Bucket Final (QuickSight)
resource "aws_s3_bucket" "final" {
  bucket = var.bucket_final_name
  force_destroy = true
}

# Bucket para scripts de Glue (infraestructura)
resource "aws_s3_bucket" "scripts" {
  bucket = "${var.project_prefix}-glue-scripts"
  force_destroy = true
}

# Subir el script de Glue
resource "aws_s3_object" "glue_script" {
  bucket = aws_s3_bucket.scripts.id
  key    = "glue_script.py"
  source = "${path.module}/src/glue_script.py"
}