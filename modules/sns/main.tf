variable "topic_name" {
  description = "The name of the SNS topic"
  type        = string
}

resource "aws_sns_topic" "main" {
  name = var.topic_name
}

output "topic_arn" {
  value = aws_sns_topic.main.arn
}