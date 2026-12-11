variable "aws_region" {
  description = "AWS region in which to create the API."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name used for the API, Lambda function, and related resources."
  type        = string
  default     = "portfolio-serverless-api"

  validation {
    condition     = can(regex("^[A-Za-z0-9-_]{1,50}$", var.project_name))
    error_message = "project_name must be 1-50 characters and contain only letters, numbers, hyphens, or underscores."
  }
}
