import boto3
import os
import csv
import io

s3 = boto3.client('s3')

def lambda_handler(event, context):
    # Obtener bucket y key del archivo subido
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    destination_bucket = os.environ['PROCESSED_BUCKET']
    
    print(f"Procesando archivo {key} desde {source_bucket}")
    
    # Leer archivo
    response = s3.get_object(Bucket=source_bucket, Key=key)
    content = response['Body'].read().decode('utf-8')
    
    # --- LOGICA DE LIMPIEZA SIMPLE ---
    # Ejemplo: Leer CSV y escribirlo tal cual (aquí pondrías tu limpieza real)
    # Convertimos a filas para simular procesamiento
    input_io = io.StringIO(content)
    reader = csv.reader(input_io)
    
    output_io = io.StringIO()
    writer = csv.writer(output_io)
    
    for row in reader:
        # Ejemplo: Si la fila tiene datos, la escribimos
        if row: 
            writer.writerow(row)
            
    # Subir al bucket procesado
    s3.put_object(Bucket=destination_bucket, Key=key, Body=output_io.getvalue())
    
    return {
        'statusCode': 200,
        'body': f"Archivo procesado y movido a {destination_bucket}"
    }