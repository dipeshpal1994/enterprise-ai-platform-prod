output "vpc_id" {
  value = module.network.vpc_id
}

output "repository_url" {
  value = module.ecr.repository_url
}
