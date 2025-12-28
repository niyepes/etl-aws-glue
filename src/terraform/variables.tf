variable "aws_region" {
  default = "us-east-1"
}

variable "project_prefix" {
  description = "Prefijo para nombrar recursos y mantenerlos unicos"
  type        = string
}

variable "bucket_raw_name" {
  description = "Nombre del bucket crudo (definir en terraform.tfvars)"
  type        = string
}

variable "bucket_processed_name" {
  description = "Nombre del bucket procesado (definir en terraform.tfvars)"
  type        = string
}

variable "bucket_final_name" {
  description = "Nombre del bucket final para QuickSight (definir en terraform.tfvars)"
  type        = string
}