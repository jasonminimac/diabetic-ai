# Infrastructure & Deployment — Diabetic AI MVP

**Date:** 2026-03-17  
**Version:** 1.0  
**Status:** Phase 1 Design  
**Platform:** AWS (free tier eligible for MVP)

---

## 1. Architecture Overview

```
┌──────────────────────────────────────────────────────────────┐
│                    CLIENT (Mobile App)                        │
│  iOS / Android (React Native)                                │
└──────────────────────────────┬───────────────────────────────┘
                               │ HTTPS
                               ↓
┌──────────────────────────────────────────────────────────────┐
│                 AWS API LAYER (CloudFront + ALB)             │
│  - TLS termination                                           │
│  - DDoS protection (Shield)                                  │
│  - API caching (optional, Phase 2)                           │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ↓
┌──────────────────────────────────────────────────────────────┐
│     APPLICATION LAYER (EC2 / Fargate with Auto-Scaling)     │
│  - Node.js + Express API                                     │
│  - WebSocket server                                          │
│  - Background jobs (CGM sync, spike detection)               │
│  - 1–3 instances (t3.micro / small for MVP)                 │
└──────────────────────────────┬───────────────────────────────┘
                               │
                 ┌─────────────┼─────────────┐
                 ↓             ↓             ↓
        ┌──────────────┐  ┌──────────┐  ┌─────────┐
        │ RDS Database │  │   Redis  │  │   S3    │
        │ (PostgreSQL  │  │ (Cache)  │  │ (Logs,  │
        │ + Timescale) │  │          │  │ Backups)│
        └──────────────┘  └──────────┘  └─────────┘
```

---

## 2. AWS Services & Costs

| Service | Tier | Usage | Monthly Cost | Notes |
|---------|------|-------|--------------|-------|
| **EC2** | t3.micro | API server (24/7) | $7–$10 | Free tier eligible (750h) |
| **RDS** | db.t3.micro | PostgreSQL (24/7) | $10–$15 | Free tier eligible (750h); backups auto |
| **S3** | Standard | Data exports, logs | <$1 | 1GB/month typical |
| **CloudFront** | Standard | CDN for assets | <$1 | Free 1TB/month egress to internet |
| **Secrets Manager** | Standard | API keys, tokens | <$1 | $0.40/secret/month |
| **CloudWatch** | Standard | Logs, metrics, alarms | <$5 | Log storage + data transfer |
| **NAT Gateway** | Standard | Outbound internet | $32 | (if RDS in private subnet; skip for MVP) |
| **Total (MVP)** | — | — | **$30–$45** | Scales as traffic grows |

**Phase 2:** Add RDS multi-AZ failover, ECS/Fargate auto-scaling, Lambda for background jobs. Cost ~$150–$250/month.

---

## 3. Local Development Setup

### Prerequisites
```bash
# macOS
brew install node postgresql docker

# Or use Docker for everything:
docker-compose up -d
```

### Development Environment

**docker-compose.yml**
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: diabetic_ai
      POSTGRES_PASSWORD: dev_password_123
      POSTGRES_DB: diabetic_ai_dev
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "diabetic_ai"]
      interval: 10s
      timeout: 5s
      retries: 5

  timescaledb:
    image: timescale/timescaledb-docker-compose:latest-pg15
    environment:
      POSTGRES_USER: diabetic_ai
      POSTGRES_PASSWORD: dev_password_123
      POSTGRES_DB: diabetic_ai_dev
    ports:
      - "5433:5432"
    volumes:
      - timescale_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "diabetic_ai"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  api:
    build:
      context: ./backend
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: postgresql://diabetic_ai:dev_password_123@postgres:5432/diabetic_ai_dev
      REDIS_URL: redis://redis:6379
      NODE_ENV: development
      JWT_SECRET: dev_jwt_secret_key
      PORT: 3000
    ports:
      - "3000:3000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    volumes:
      - ./backend:/app
      - /app/node_modules
    command: npm run dev

volumes:
  postgres_data:
  timescale_data:

networks:
  default:
    name: diabetic-ai-dev
```

**Setup:**
```bash
# 1. Clone repo
git clone <repo> && cd diabetic-ai

# 2. Copy env files
cp .env.example .env.local
cp backend/.env.example backend/.env.local

# 3. Edit .env.local with dev credentials
vim .env.local

# 4. Start services
docker-compose up -d

# 5. Run migrations
docker-compose exec api npm run migrate

# 6. Seed data (optional)
docker-compose exec api npm run seed

# 7. Check health
curl http://localhost:3000/health
```

**Database Access:**
```bash
# Access PostgreSQL
docker-compose exec postgres psql -U diabetic_ai -d diabetic_ai_dev

# View Redis
docker-compose exec redis redis-cli

# View logs
docker-compose logs -f api
```

---

## 4. Backend Deployment (AWS)

### 4.1 Containerization

**Dockerfile (Node.js API)**
```dockerfile
# Stage 1: Build
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# Stage 2: Runtime
FROM node:20-alpine

WORKDIR /app

ENV NODE_ENV=production

COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/package*.json ./

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD node -e "require('http').get('http://localhost:3000/health', (r) => {if (r.statusCode !== 200) throw new Error(r.statusCode)})"

CMD ["node", "dist/index.js"]
```

**Build & Push to ECR:**
```bash
# 1. Create ECR repository
aws ecr create-repository --repository-name diabetic-ai-api --region us-east-1

# 2. Build image
docker build -t diabetic-ai-api:latest ./backend

# 3. Tag for ECR
docker tag diabetic-ai-api:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/diabetic-ai-api:latest

# 4. Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com

# 5. Push
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/diabetic-ai-api:latest
```

### 4.2 Infrastructure as Code (Terraform)

**main.tf**
```hcl
terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "diabetic-ai-terraform"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-locks"
  }
}

provider "aws" {
  region = var.aws_region
  default_tags {
    tags = {
      Project     = "diabetic-ai"
      Environment = var.environment
      ManagedBy   = "Terraform"
    }
  }
}

# VPC
resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true
  tags = { Name = "diabetic-ai-vpc" }
}

# Public Subnets (2 AZs for HA)
resource "aws_subnet" "public_1a" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "us-east-1a"
  map_public_ip_on_launch = true
  tags = { Name = "public-1a" }
}

resource "aws_subnet" "public_1b" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.2.0/24"
  availability_zone       = "us-east-1b"
  map_public_ip_on_launch = true
  tags = { Name = "public-1b" }
}

# Private Subnets (for RDS)
resource "aws_subnet" "private_1a" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.11.0/24"
  availability_zone = "us-east-1a"
  tags = { Name = "private-1a" }
}

resource "aws_subnet" "private_1b" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.12.0/24"
  availability_zone = "us-east-1b"
  tags = { Name = "private-1b" }
}

# Internet Gateway
resource "aws_internet_gateway" "main" {
  vpc_id = aws_vpc.main.id
  tags = { Name = "diabetic-ai-igw" }
}

# Route Table (Public)
resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block      = "0.0.0.0/0"
    gateway_id      = aws_internet_gateway.main.id
  }
  tags = { Name = "public-rt" }
}

resource "aws_route_table_association" "public_1a" {
  subnet_id      = aws_subnet.public_1a.id
  route_table_id = aws_route_table.public.id
}

resource "aws_route_table_association" "public_1b" {
  subnet_id      = aws_subnet.public_1b.id
  route_table_id = aws_route_table.public.id
}

# Security Group (ALB)
resource "aws_security_group" "alb" {
  vpc_id = aws_vpc.main.id
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = { Name = "alb-sg" }
}

# Security Group (EC2/ECS)
resource "aws_security_group" "app" {
  vpc_id = aws_vpc.main.id
  ingress {
    from_port       = 3000
    to_port         = 3000
    protocol        = "tcp"
    security_groups = [aws_security_group.alb.id]
  }
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # Restrict to your IP in prod
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = { Name = "app-sg" }
}

# Security Group (RDS)
resource "aws_security_group" "rds" {
  vpc_id = aws_vpc.main.id
  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.app.id]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = { Name = "rds-sg" }
}

# RDS PostgreSQL
resource "aws_db_subnet_group" "main" {
  subnet_ids = [aws_subnet.private_1a.id, aws_subnet.private_1b.id]
}

resource "aws_db_instance" "postgres" {
  identifier       = "diabetic-ai-db"
  engine           = "postgres"
  engine_version   = "15.2"
  instance_class   = "db.t3.micro"
  allocated_storage = 20 # GB
  storage_type     = "gp3"
  storage_encrypted = true
  
  db_name  = "diabetic_ai"
  username = "admin"
  password = random_password.db_password.result # Use AWS Secrets Manager in production
  
  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.rds.id]
  
  multi_az               = false # Enable in production
  publicly_accessible    = false
  backup_retention_period = 7
  backup_window          = "03:00-04:00"
  maintenance_window     = "mon:04:00-mon:05:00"
  
  skip_final_snapshot = false
  final_snapshot_identifier = "diabetic-ai-db-final-snapshot-${formatdate("YYYY-MM-DD-hhmm", timestamp())}"
  
  tags = { Name = "diabetic-ai-db" }
}

# Enable TimescaleDB extension (done post-launch via AWS RDS parameter group)
resource "aws_db_parameter_group" "postgres" {
  family = "postgres15"
  name   = "diabetic-ai-postgres15"
  
  parameter {
    name  = "shared_preload_libraries"
    value = "timescaledb"
    apply_method = "pending-reboot"
  }
}

# ALB
resource "aws_lb" "main" {
  name               = "diabetic-ai-alb"
  internal           = false
  load_balancer_type = "application"
  security_groups    = [aws_security_group.alb.id]
  subnets            = [aws_subnet.public_1a.id, aws_subnet.public_1b.id]
  enable_deletion_protection = false
}

resource "aws_lb_target_group" "api" {
  name        = "diabetic-ai-api"
  port        = 3000
  protocol    = "HTTP"
  vpc_id      = aws_vpc.main.id
  target_type = "ip"
  
  health_check {
    healthy_threshold   = 2
    unhealthy_threshold = 2
    timeout             = 3
    interval            = 30
    path                = "/health"
    matcher             = "200"
  }
}

resource "aws_lb_listener" "http" {
  load_balancer_arn = aws_lb.main.arn
  port              = "80"
  protocol          = "HTTP"
  
  default_action {
    type = "redirect"
    redirect {
      port        = "443"
      protocol    = "HTTPS"
      status_code = "HTTP_301"
    }
  }
}

# (Add HTTPS listener with ACM certificate in production)

# ECS Cluster
resource "aws_ecs_cluster" "main" {
  name = "diabetic-ai-cluster"
  
  setting {
    name  = "containerInsights"
    value = "enabled"
  }
}

resource "aws_ecs_cluster_capacity_providers" "main" {
  cluster_name = aws_ecs_cluster.main.name
  capacity_providers = ["FARGATE", "FARGATE_SPOT"]
  
  default_capacity_provider_strategy {
    base              = 1
    weight            = 100
    capacity_provider = "FARGATE"
  }
}

# ECS Task Definition
resource "aws_ecs_task_definition" "api" {
  family                   = "diabetic-ai-api"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"  # 0.25 vCPU
  memory                   = "512"  # 512 MB
  execution_role_arn       = aws_iam_role.ecs_task_execution_role.arn
  task_role_arn            = aws_iam_role.ecs_task_role.arn
  
  container_definitions = jsonencode([{
    name      = "api"
    image     = "${data.aws_caller_identity.current.account_id}.dkr.ecr.${var.aws_region}.amazonaws.com/diabetic-ai-api:latest"
    essential = true
    portMappings = [{
      containerPort = 3000
      hostPort      = 3000
      protocol      = "tcp"
    }]
    environment = [
      { name = "DATABASE_URL", value = "postgresql://${aws_db_instance.postgres.username}:${aws_db_instance.postgres.password}@${aws_db_instance.postgres.endpoint}/diabetic_ai" },
      { name = "NODE_ENV", value = var.environment },
      { name = "PORT", value = "3000" }
    ]
    secrets = [
      { name = "JWT_SECRET", valueFrom = aws_secretsmanager_secret.jwt_secret.arn }
    ]
    logConfiguration = {
      logDriver = "awslogs"
      options = {
        "awslogs-group"         = aws_cloudwatch_log_group.ecs.name
        "awslogs-region"        = var.aws_region
        "awslogs-stream-prefix" = "ecs"
      }
    }
  }])
}

# ECS Service
resource "aws_ecs_service" "api" {
  name            = "diabetic-ai-api-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.api.arn
  desired_count   = 1
  launch_type     = "FARGATE"
  
  network_configuration {
    subnets         = [aws_subnet.public_1a.id, aws_subnet.public_1b.id]
    security_groups = [aws_security_group.app.id]
    assign_public_ip = true
  }
  
  load_balancer {
    target_group_arn = aws_lb_target_group.api.arn
    container_name   = "api"
    container_port   = 3000
  }
  
  depends_on = [aws_lb_listener.http]
}

# Auto Scaling Target
resource "aws_appautoscaling_target" "ecs_target" {
  max_capacity       = 3
  min_capacity       = 1
  resource_id        = "service/${aws_ecs_cluster.main.name}/${aws_ecs_service.api.name}"
  scalable_dimension = "ecs:service:DesiredCount"
  service_namespace  = "ecs"
}

# Auto Scaling Policy (CPU)
resource "aws_appautoscaling_policy" "ecs_policy_cpu" {
  name               = "cpu-autoscaling"
  policy_type        = "TargetTrackingScaling"
  resource_id        = aws_appautoscaling_target.ecs_target.resource_id
  scalable_dimension = aws_appautoscaling_target.ecs_target.scalable_dimension
  service_namespace  = aws_appautoscaling_target.ecs_target.service_namespace
  
  target_tracking_scaling_policy_configuration {
    predefined_metric_specification {
      predefined_metric_type = "ECSServiceAverageCPUUtilization"
    }
    target_value = 70.0
  }
}

# CloudWatch Log Group
resource "aws_cloudwatch_log_group" "ecs" {
  name              = "/ecs/diabetic-ai-api"
  retention_in_days = 7
}

# Secrets Manager (for JWT secret, Dexcom credentials, etc.)
resource "aws_secretsmanager_secret" "jwt_secret" {
  name = "diabetic-ai/jwt-secret"
  recovery_window_in_days = 7
}

resource "aws_secretsmanager_secret_version" "jwt_secret" {
  secret_id     = aws_secretsmanager_secret.jwt_secret.id
  secret_string = random_password.jwt_secret.result
}

# CloudWatch Alarms
resource "aws_cloudwatch_metric_alarm" "api_errors" {
  alarm_name          = "diabetic-ai-api-errors"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "HTTPCode_Target_5XX"
  namespace           = "AWS/ApplicationELB"
  period              = 300
  statistic           = "Sum"
  threshold           = 5
  alarm_description   = "Alert if API error rate > 5 in 5 minutes"
}

# Outputs
output "alb_dns_name" {
  value = aws_lb.main.dns_name
  description = "DNS name of the load balancer"
}

output "rds_endpoint" {
  value = aws_db_instance.postgres.endpoint
  description = "RDS database endpoint"
}
```

**variables.tf**
```hcl
variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "environment" {
  type    = string
  default = "staging"
}
```

**Deploy:**
```bash
# Initialize Terraform
terraform init

# Plan
terraform plan -out=tfplan

# Apply
terraform apply tfplan

# Destroy (for cleanup)
terraform destroy
```

---

## 5. CI/CD Pipeline (GitHub Actions)

**.github/workflows/deploy.yml**
```yaml
name: Deploy to AWS

on:
  push:
    branches:
      - main
      - staging
  pull_request:
    branches:
      - main

env:
  AWS_REGION: us-east-1
  ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
  IMAGE_NAME: diabetic-ai-api

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: 'backend/package-lock.json'
      
      - name: Install dependencies
        working-directory: ./backend
        run: npm ci
      
      - name: Run tests
        working-directory: ./backend
        run: npm run test:ci
      
      - name: Build
        working-directory: ./backend
        run: npm run build
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-region: ${{ env.AWS_REGION }}
          role-to-assume: ${{ secrets.AWS_ROLE_TO_ASSUME }}
      
      - name: Login to ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v2
      
      - name: Build Docker image
        working-directory: ./backend
        run: |
          docker build \
            -t ${{ env.ECR_REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }} \
            -t ${{ env.ECR_REGISTRY }}/${{ env.IMAGE_NAME }}:latest \
            .
      
      - name: Push Docker image
        run: |
          docker push ${{ env.ECR_REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
          docker push ${{ env.ECR_REGISTRY }}/${{ env.IMAGE_NAME }}:latest
      
      - name: Deploy to ECS
        run: |
          aws ecs update-service \
            --cluster diabetic-ai-cluster \
            --service diabetic-ai-api-service \
            --force-new-deployment \
            --region ${{ env.AWS_REGION }}

  notify:
    runs-on: ubuntu-latest
    needs: build
    if: always()
    
    steps:
      - name: Notify Slack
        uses: slackapi/slack-github-action@v1
        with:
          webhook-url: ${{ secrets.SLACK_WEBHOOK }}
          payload: |
            {
              "text": "Deployment ${{ job.status }} for commit ${{ github.sha }}"
            }
```

---

## 6. Database Backup & Recovery

### Automated RDS Backups
- **Daily snapshots:** 7-day retention (AWS RDS auto)
- **WAL archiving:** Continuous to S3
- **Point-in-time recovery:** Restore to any moment within 7 days

### Manual Backup (Phase 2)
```bash
# Export database for long-term archive
pg_dump postgresql://admin:password@diabetic-ai-db.xxx.us-east-1.rds.amazonaws.com/diabetic_ai \
  | gzip > backup_$(date +%Y%m%d_%H%M%S).sql.gz

# Upload to S3
aws s3 cp backup_*.sql.gz s3://diabetic-ai-backups/
```

### Recovery Procedure
```bash
# 1. Restore from snapshot (via AWS console or CLI)
aws rds restore-db-instance-from-db-snapshot \
  --db-instance-identifier diabetic-ai-db-restored \
  --db-snapshot-identifier <snapshot-id>

# 2. Verify data integrity
# 3. Update connection strings
# 4. Run migrations (if schema changed)
# 5. Test
# 6. Swap (update ALB to point to new DB)
```

---

## 7. Monitoring & Observability

### CloudWatch Dashboards

Create dashboard for:
- API response times (p50, p95, p99)
- Error rates (4xx, 5xx)
- Database connections + query latency
- RDS CPU/memory/disk usage
- ECS task count + memory utilization

### Logging

**Application Logs (Pino)**
```typescript
import pino from 'pino';

const logger = pino({
  level: process.env.LOG_LEVEL || 'info',
  transport: {
    target: 'pino-pretty',
    options: { colorize: process.env.NODE_ENV === 'development' }
  }
});

// Logs automatically sent to CloudWatch via ECS
```

**Query Logs**
```sql
-- Enable slow query logging (RDS parameter group)
log_min_duration_statement = 1000 -- Log queries > 1s
```

### Alerts

- **API Error Rate > 5%:** Page on-call engineer
- **Database CPU > 80%:** Notify ops team
- **Disk Space > 90%:** Prepare to expand volume
- **WebSocket connections > 1000:** Prepare for load increase

---

## 8. Disaster Recovery

### RPO/RTO Targets (Phase 1)
- **RPO (Recovery Point Objective):** 1 hour (daily backups sufficient)
- **RTO (Recovery Time Objective):** 4 hours (manual restore + test)

### Phase 2: High Availability
- Multi-AZ RDS failover: automatic (< 2 min)
- Multi-region backups: async replication
- Load balancer health checks: auto-replacement of failed instances

---

## 9. Security & Compliance

### Encryption
- **In-flight:** TLS 1.3 (ALB + RDS)
- **At-rest:** AES-256 (RDS encryption)

### Secrets Management
```bash
# Store secrets in AWS Secrets Manager
aws secretsmanager create-secret \
  --name diabetic-ai/dexcom-client-id \
  --secret-string "dexcom_client_id_value"

# Retrieve in code
const secret = await secretsClient.getSecretValue({ SecretId: 'diabetic-ai/dexcom-client-id' });
```

### IAM Policies
- ECS task role: Read from Secrets Manager, write to S3 (data exports)
- ALB role: Read certificates from ACM
- EC2 instance profile: Read from ECR, write to CloudWatch

### Audit Logging
- All AWS API calls logged to CloudTrail
- Application audit logs in database (`audit_logs` table)
- Retention: 7 years (healthcare compliance)

---

## 10. Cost Optimization

### Current (MVP)
- Use **t3.micro** (free tier) for EC2 + RDS
- **S3 Standard** for infrequent data (logs auto-deleted after 30 days)
- **CloudFront:** Free 1TB/month egress

### Phase 2
- **Reserved Instances:** 30–40% savings (commit to 1–3 years)
- **Savings Plans:** Compute savings for EC2 + RDS
- **S3 Intelligent-Tiering:** Auto-move old logs to Glacier
- **RDS Aurora Serverless:** Auto-scale capacity based on demand

---

## 11. Deployment Checklist

### Pre-Deployment
- [ ] All tests passing (unit + integration)
- [ ] Code review approved
- [ ] Database migrations tested locally
- [ ] Secrets configured in AWS Secrets Manager
- [ ] DNS record updated (if domain change)
- [ ] SSL certificate valid
- [ ] Backup taken of current production

### Deployment
- [ ] Merge to `main` branch
- [ ] GitHub Actions pipeline runs
- [ ] Docker image built and pushed to ECR
- [ ] ECS service updated with new image
- [ ] Health checks pass (ALB target group green)
- [ ] Smoke tests passed (basic API calls)
- [ ] Logs checked for errors

### Post-Deployment
- [ ] Monitor error rates for 30 minutes
- [ ] Check database query performance
- [ ] Verify WebSocket connections stable
- [ ] Mobile app versions compatible
- [ ] Notify team (Slack, email)
- [ ] Document deployment (date, version, changes)

---

## 12. Next Steps

1. **Terraform infrastructure:** Apply to AWS (plan first, review, then apply)
2. **GitHub Actions:** Configure CI/CD pipeline
3. **Database setup:** Create RDS instance, run migrations
4. **API deployment:** Build Docker image, push to ECR, update ECS service
5. **SSL certificate:** Request from Let's Encrypt (free) or AWS ACM
6. **Domain DNS:** Point to ALB DNS name
7. **Monitoring setup:** Create CloudWatch dashboard + alarms
8. **Backup automation:** Configure RDS backups
9. **Documentation:** Write runbook for common ops tasks

---

**Authored by:** MVP Engineer  
**Status:** Ready for implementation  
**Last Updated:** 2026-03-17
