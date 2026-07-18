provider "aws" {
  region = var.aws_region
}

module "network" {
  source = "../../modules/network"

  name = "enterprise-ai-staging"
}

module "ecr" {
  source = "../../modules/ecr"

  name = "enterprise-ai-platform-staging"
}
