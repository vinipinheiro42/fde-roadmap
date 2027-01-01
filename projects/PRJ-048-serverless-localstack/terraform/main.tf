terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "5.82.2"
    }
  }
}

variable "lambda_endpoint" {
  type    = string
  default = "http://172.17.0.1:4566"
}

provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true
  endpoints {
    apigateway = "http://127.0.0.1:4566"
    dynamodb   = "http://127.0.0.1:4566"
    iam        = "http://127.0.0.1:4566"
    lambda     = "http://127.0.0.1:4566"
    sqs        = "http://127.0.0.1:4566"
    sts        = "http://127.0.0.1:4566"
  }
}

resource "aws_dynamodb_table" "keys" {
  name         = "idempotency_keys"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "idempotency_key"
  attribute {
    name = "idempotency_key"
    type = "S"
  }
}

resource "aws_sqs_queue" "dlq" {
  name = "dispute-dlq"
}

resource "aws_sqs_queue" "events" {
  name = "dispute-events"
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.dlq.arn
    maxReceiveCount     = 1
  })
}

resource "aws_iam_role" "lambda" {
  name = "prj048-lambda"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
    }]
  })
}

resource "aws_lambda_function" "intake" {
  function_name    = "prj048-intake"
  role             = aws_iam_role.lambda.arn
  handler          = "handler.handler"
  runtime          = "python3.12"
  filename         = "${path.module}/intake.zip"
  source_code_hash = filebase64sha256("${path.module}/intake.zip")
  timeout          = 10
  environment {
    variables = {
      TABLE     = aws_dynamodb_table.keys.name
      QUEUE_URL = aws_sqs_queue.events.url
      DLQ_URL   = aws_sqs_queue.dlq.url
      AWS_ENDPOINT = var.lambda_endpoint
    }
  }
}

output "function_name" {
  value = aws_lambda_function.intake.function_name
}

output "queue_url" {
  value = aws_sqs_queue.events.url
}

output "dlq_url" {
  value = aws_sqs_queue.dlq.url
}
