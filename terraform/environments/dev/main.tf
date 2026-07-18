provider "aws" {
  region = var.aws_region
}

module "network" {
  source = "../../modules/network"

  name = "enterprise-ai-dev"
}

module "ecr" {
  source = "../../modules/ecr"

  name = "enterprise-ai-platform-dev"
}
