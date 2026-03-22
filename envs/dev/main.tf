provider "aws" {
  region = "eu-central-1"
}

locals {
  prefix = "matvieiev-maksym-18"
}

module "notifications" {
  source     = "../../modules/sns"
  topic_name = "${local.prefix}-topic"
}

module "backend" {
  source        = "../../modules/lambda"
  function_name = "${local.prefix}-api-handler"
  source_file   = "${path.root}/../../src/app.py"
  sns_topic_arn = module.notifications.topic_arn
}

module "api" {
  source               = "../../modules/api_gateway"
  api_name             = "${local.prefix}-http-api"
  lambda_invoke_arn    = module.backend.invoke_arn
  lambda_function_name = module.backend.function_name
}

output "api_url" {
  value = module.api.api_endpoint
}

output "sns_topic_arn" {
  value = module.notifications.topic_arn
}