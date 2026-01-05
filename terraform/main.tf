provider "aws" {
  region = "us-east-1"
}

# 1. S3 Bucket for Data Storage (Data Lake)
resource "aws_s3_bucket" "dadosfera_datalake" {
  bucket = "dadosfera-case-datalake-unique-id"
  
  tags = {
    Name        = "Dadosfera Data Lake"
    Environment = "Dev"
  }
}

resource "aws_s3_bucket_acl" "datalake_acl" {
  bucket = aws_s3_bucket.dadosfera_datalake.id
  acl    = "private"
}

# 2. ECR Repository for Docker Image
resource "aws_ecr_repository" "dadosfera_app" {
  name                 = "dadosfera-app"
  image_tag_mutability = "MUTABLE"
}

# 3. Simple EC2 Instance to run the pipeline (Simulation)
resource "aws_instance" "app_server" {
  ami           = "ami-0c55b159cbfafe1f0" # Amazon Linux 2
  instance_type = "t2.micro"

  tags = {
    Name = "DadosferaAppServer"
  }
}
