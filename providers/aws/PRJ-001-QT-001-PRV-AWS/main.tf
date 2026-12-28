# PRJ-001-QT-001-PRV-AWS
# Receita de deploy do Adapter Go REST→SOAP (PRJ-001-QT-001) na AWS:
# ECS Fargate em subnets privadas + PrivateLink (endpoint service) + KMS.
#
# Receita de referência para estudo: revise IDs de rede, políticas e custos antes de aplicar.

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

locals {
  name = lower("${var.project_id}-${replace(var.quick_tool_id, "${var.project_id}-", "")}-prv-aws")
  tags = {
    Project   = var.project_id
    QuickTool = var.quick_tool_id
    Provider  = "PRV-AWS"
    ManagedBy = "terraform"
  }
}

# --- Criptografia (KMS) -------------------------------------------------------

resource "aws_kms_key" "adapter" {
  description             = "Chave KMS para logs e segredos do ${var.quick_tool_id}"
  deletion_window_in_days = 7
  enable_key_rotation     = true
  tags                    = local.tags
}

resource "aws_kms_alias" "adapter" {
  name          = "alias/${local.name}"
  target_key_id = aws_kms_key.adapter.key_id
}

# --- Rede e segurança ---------------------------------------------------------

resource "aws_security_group" "adapter" {
  name        = "${local.name}-adapter"
  description = "Adapter Go: entrada apenas do NLB interno, saída apenas para o ERP SOAP"
  vpc_id      = var.vpc_id
  tags        = local.tags

  ingress {
    description     = "HTTP do NLB interno"
    from_port       = 8080
    to_port         = 8080
    protocol        = "tcp"
    security_groups = [aws_security_group.nlb.id]
  }

  egress {
    description = "Saída para o ERP legado SOAP dentro da VPC"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }
}

resource "aws_security_group" "nlb" {
  name        = "${local.name}-nlb"
  description = "NLB interno exposto via PrivateLink"
  vpc_id      = var.vpc_id
  tags        = local.tags

  ingress {
    description = "HTTPS vindo do PrivateLink"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }

  egress {
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }
}

# --- ECS Fargate privado ------------------------------------------------------

resource "aws_ecs_cluster" "adapter" {
  name = local.name
  tags = local.tags

  setting {
    name  = "containerInsights"
    value = "enabled"
  }
}

resource "aws_cloudwatch_log_group" "adapter" {
  name              = "/fde/${local.name}"
  retention_in_days = 30
  kms_key_id        = aws_kms_key.adapter.arn
  tags              = local.tags
}

resource "aws_iam_role" "task_execution" {
  name = "${local.name}-exec"
  tags = local.tags

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "ecs-tasks.amazonaws.com" }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "task_execution" {
  role       = aws_iam_role.task_execution.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
}

resource "aws_iam_role_policy" "read_soap_secret" {
  name = "${local.name}-read-secret"
  role = aws_iam_role.task_execution.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect   = "Allow"
        Action   = ["secretsmanager:GetSecretValue"]
        Resource = [var.soap_credentials_secret_arn]
      },
      {
        Effect   = "Allow"
        Action   = ["kms:Decrypt"]
        Resource = [aws_kms_key.adapter.arn]
      }
    ]
  })
}

resource "aws_ecs_task_definition" "adapter" {
  family                   = local.name
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = "256"
  memory                   = "512"
  execution_role_arn       = aws_iam_role.task_execution.arn
  tags                     = local.tags

  container_definitions = jsonencode([{
    name         = "adapter"
    image        = var.adapter_image
    essential    = true
    portMappings = [{ containerPort = 8080, protocol = "tcp" }]
    environment = [
      { name = "SOAP_ENDPOINT", value = var.soap_endpoint },
      { name = "ADAPTER_TIMEOUT_MS", value = tostring(var.adapter_timeout_ms) },
      { name = "PORT", value = "8080" }
    ]
    secrets = [
      { name = "SOAP_CREDENTIALS", valueFrom = var.soap_credentials_secret_arn }
    ]
    logConfiguration = {
      logDriver = "awslogs"
      options = {
        awslogs-group         = aws_cloudwatch_log_group.adapter.name
        awslogs-region        = var.aws_region
        awslogs-stream-prefix = "adapter"
      }
    }
  }])
}

resource "aws_lb" "internal" {
  name               = substr(local.name, 0, 32)
  internal           = true
  load_balancer_type = "network"
  subnets            = var.private_subnet_ids
  security_groups    = [aws_security_group.nlb.id]
  tags               = local.tags
}

resource "aws_lb_target_group" "adapter" {
  name        = substr("${local.name}-tg", 0, 32)
  port        = 8080
  protocol    = "TCP"
  target_type = "ip"
  vpc_id      = var.vpc_id
  tags        = local.tags

  health_check {
    protocol = "TCP"
  }
}

resource "aws_lb_listener" "https" {
  load_balancer_arn = aws_lb.internal.arn
  port              = 443
  protocol          = "TCP"

  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.adapter.arn
  }
}

resource "aws_ecs_service" "adapter" {
  name            = local.name
  cluster         = aws_ecs_cluster.adapter.id
  task_definition = aws_ecs_task_definition.adapter.arn
  desired_count   = var.desired_count
  launch_type     = "FARGATE"

  network_configuration {
    subnets          = var.private_subnet_ids
    security_groups  = [aws_security_group.adapter.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.adapter.arn
    container_name   = "adapter"
    container_port   = 8080
  }

  depends_on = [aws_lb_listener.https]
}

# --- PrivateLink --------------------------------------------------------------

resource "aws_vpc_endpoint_service" "adapter" {
  acceptance_required        = true
  network_load_balancer_arns = [aws_lb.internal.arn]
  allowed_principals         = var.platform_principal_arns
  tags                       = merge(local.tags, { Name = "${local.name}-privatelink" })
}

output "privatelink_service_name" {
  description = "Nome do endpoint service PrivateLink para a plataforma consumir."
  value       = aws_vpc_endpoint_service.adapter.service_name
}

output "kms_key_arn" {
  value = aws_kms_key.adapter.arn
}
