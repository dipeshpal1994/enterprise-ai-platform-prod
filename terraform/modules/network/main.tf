variable "name" {
  type = string
}

variable "cidr_block" {
  type    = string
  default = "10.0.0.0/16"
}

resource "aws_vpc" "this" {
  cidr_block           = var.cidr_block
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = var.name
    Application = "enterprise-ai-platform"
    ManagedBy   = "terraform"
  }
}

resource "aws_default_security_group" "this" {
  vpc_id = aws_vpc.this.id

  tags = {
    Name        = "${var.name}-default-deny"
    Application = "enterprise-ai-platform"
    ManagedBy   = "terraform"
  }
}

output "vpc_id" {
  value = aws_vpc.this.id
}
