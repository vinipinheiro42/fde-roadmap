# Receita de estudo. Nao foi aplicada em nenhuma conta.
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "name_prefix" {
  type    = string
  default = "prj005-fraud"
}

resource "aws_sqs_queue" "alerts" {
  name = "${var.name_prefix}-alerts"
}

resource "aws_sqs_queue" "dlq" {
  name = "${var.name_prefix}-dlq"
}

resource "aws_dynamodb_table" "cases" {
  name         = "${var.name_prefix}-cases"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "case_id"
  attribute {
    name = "case_id"
    type = "S"
  }
}
