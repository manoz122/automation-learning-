import json

from src.handler import lambda_handler


def test_root_returns_welcome_message():
    response = lambda_handler({"rawPath": "/"}, None)

    assert response["statusCode"] == 200
    assert response["headers"]["content-type"] == "application/json"
    assert json.loads(response["body"]) == {
        "message": "Hello from the AWS Serverless API"
    }


def test_health_returns_ok():
    response = lambda_handler({"rawPath": "/health"}, None)

    assert response["statusCode"] == 200
    assert json.loads(response["body"]) == {"status": "ok"}


def test_unknown_path_returns_not_found():
    response = lambda_handler({"rawPath": "/missing"}, None)

    assert response["statusCode"] == 404
    assert json.loads(response["body"]) == {"message": "Not found"}
