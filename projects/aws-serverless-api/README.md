# AWS Serverless API

A small Python HTTP API provisioned with Terraform and served by AWS Lambda behind API Gateway. The project is intentionally compact so the infrastructure, permissions, tests, and deployment process are easy to inspect.

## Architecture

```mermaid
flowchart LR
    Client[HTTP client] -->|GET / or /health| Gateway[API Gateway HTTP API]
    Gateway -->|Lambda proxy integration| Function[Python Lambda]
    Function -->|execution logs| Logs[CloudWatch Logs]
    Terraform[Terraform] -. provisions .-> Gateway
    Terraform -. provisions .-> Function
    Terraform -. provisions .-> Logs
```

## What this demonstrates

- Python handler with automated tests and no third-party runtime dependencies
- AWS infrastructure defined in Terraform instead of manual console steps
- Separate IAM execution role with permissions limited to this function's log group
- API Gateway HTTP API with a health endpoint
- CloudWatch log retention configured to seven days
- GitHub Actions checks for tests and Terraform formatting/validation
- Explicit teardown instructions to avoid leaving billable resources running

## API

| Method | Path | Response |
| --- | --- | --- |
| `GET` | `/` | `{"message":"Hello from the AWS Serverless API"}` |
| `GET` | `/health` | `{"status":"ok"}` |

## Run the tests

Requirements: Python 3.12 or newer and pip.

```bash
cd projects/aws-serverless-api
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Deploy to AWS

Requirements: Terraform 1.6+, AWS CLI, and an AWS identity with permissions to create Lambda, API Gateway, IAM roles/policies, and CloudWatch log groups. Configure credentials using your normal AWS SSO/profile flow; do not put access keys in this repository.

```bash
cd projects/aws-serverless-api/infra
aws sts get-caller-identity
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
terraform output -raw api_endpoint
```

Try the returned endpoint and its `/health` path. When finished, remove the resources:

```bash
terraform destroy
```

AWS may charge for deployed resources, including API requests and logging. Review current AWS pricing, deploy only in an account you control, and run `terraform destroy` when finished. Local tests and CI do not create AWS resources.

## Repository layout

```text
src/handler.py       Lambda request handler
tests/               Unit tests
infra/               Terraform configuration
requirements-dev.txt Test dependency
```

## Next improvements

- Add a deployment workflow using GitHub Actions OIDC and a remote Terraform state backend.
- Add structured logs, request validation, and an API-level integration test.
- Add a small load test and document observed latency and cost assumptions.
