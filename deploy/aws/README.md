# AWS

The AWS Copilot CLI turns the repository into an ECS Fargate service behind
an Application Load Balancer, with the infrastructure described for you.

## One time setup

```bash
pip install aws-copilot-cli
copilot app init
```

Copy `copilot/app.yml` over the file Copilot created, then:

```bash
copilot svc init --name digital-twin --svc-type "Load Balanced Web Service"
```

Copy `copilot/service.yml` over that file as well, and deploy:

```bash
copilot svc deploy
```

## What Copilot creates

| Resource | Purpose |
|---|---|
| ECS cluster and Fargate service | Runs the container image |
| Application Load Balancer | The public address and the health check |
| Amazon ECR repository | Holds the image |
| Cloud Map service discovery | Lets the services find each other |

The public address is printed at the end of the deployment and is also
available with `copilot svc show`.

## Cost

The Application Load Balancer is billed hourly even when no request arrives,
which is the one part of this deployment that costs money. The Fargate task
itself can be scaled to zero with `copilot svc deploy --scale 0`.

## Secrets

```bash
copilot svc secret init
```

Add `GROQ_API_KEY` to the secret file and run `copilot svc deploy` again.
