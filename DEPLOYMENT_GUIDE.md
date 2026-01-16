# Production Deployment Guide

## 🚀 Deploying Campus Security System to Production

This guide covers deploying the Campus Security System with all security features enabled.

## 📋 Pre-Deployment Checklist

### 1. Security Configuration

- [ ] Generate strong `SECRET_KEY` (32+ characters)
- [ ] Generate strong `JWT_SECRET_KEY` (32+ characters)
- [ ] Generate `ENCRYPTION_KEY` using Fernet
- [ ] Set `FLASK_ENV=production`
- [ ] Configure `CORS_ORIGINS` for your domain
- [ ] Enable `SESSION_COOKIE_SECURE=true`
- [ ] Enable `JWT_COOKIE_SECURE=true`

### 2. User Management

- [ ] Change default admin password
- [ ] Create production user accounts
- [ ] Delete or disable test accounts
- [ ] Review user roles and permissions

### 3. Database

- [ ] Backup existing database
- [ ] Run encryption migration if needed
- [ ] Set up automated backups
- [ ] Consider PostgreSQL for production

### 4. Application

- [ ] Test all features locally
- [ ] Run security verification script
- [ ] Review audit logs
- [ ] Test rate limiting
- [ ] Verify HTTPS works

## 🔧 Environment Configuration

### Production `.env` File

```env
# Flask Configuration
FLASK_ENV=production
DEBUG=False

# Security Keys (CHANGE THESE!)
SECRET_KEY=your-production-secret-key-min-32-chars
JWT_SECRET_KEY=your-production-jwt-secret-key-min-32-chars
ENCRYPTION_KEY=your-fernet-encryption-key

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/campus_security
# Or for SQLite: sqlite:///instance/campus_security.db

# CORS (your production domain)
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Security Settings
SESSION_COOKIE_SECURE=true
JWT_COOKIE_SECURE=true
SESSION_COOKIE_HTTPONLY=true
SESSION_COOKIE_SAMESITE=Strict

# Rate Limiting (optional: use Redis for distributed systems)
RATELIMIT_STORAGE_URL=redis://localhost:6379
```

### Generate Production Keys

```bash
# Generate SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Generate JWT_SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Generate ENCRYPTION_KEY
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

## 🐳 Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create instance directory
RUN mkdir -p instance

# Expose port
EXPOSE 5000

# Run application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - DATABASE_URL=postgresql://postgres:password@db:5432/campus_security
    env_file:
      - .env
    depends_on:
      - db
      - redis
    volumes:
      - ./instance:/app/instance

  db:
    image: postgres:14
    environment:
      - POSTGRES_DB=campus_security
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web

volumes:
  postgres_data:
```

### Deploy with Docker

```bash
# Build and start
docker-compose up -d

# Initialize security
docker-compose exec web python init_security.py

# Verify
docker-compose exec web python verify_security.py

# View logs
docker-compose logs -f web
```

## 🌐 Nginx Configuration

### nginx.conf

```nginx
events {
    worker_connections 1024;
}

http {
    upstream app {
        server web:5000;
    }

    # Redirect HTTP to HTTPS
    server {
        listen 80;
        server_name yourdomain.com www.yourdomain.com;
        return 301 https://$server_name$request_uri;
    }

    # HTTPS Server
    server {
        listen 443 ssl http2;
        server_name yourdomain.com www.yourdomain.com;

        # SSL Configuration
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers HIGH:!aNULL:!MD5;
        ssl_prefer_server_ciphers on;

        # Security Headers
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
        add_header X-Frame-Options "DENY" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-XSS-Protection "1; mode=block" always;

        # Proxy Settings
        location / {
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Static Files
        location /static {
            alias /app/static;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }
    }
}
```

## ☁️ Cloud Platform Deployment

### Heroku

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-app-name

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Add Redis
heroku addons:create heroku-redis:hobby-dev

# Set environment variables
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
heroku config:set JWT_SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
heroku config:set ENCRYPTION_KEY=$(python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")

# Deploy
git push heroku main

# Initialize security
heroku run python init_security.py

# Open app
heroku open
```

### AWS Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.9 campus-security

# Create environment
eb create campus-security-prod

# Set environment variables
eb setenv FLASK_ENV=production \
  SECRET_KEY=your-secret-key \
  JWT_SECRET_KEY=your-jwt-secret \
  ENCRYPTION_KEY=your-encryption-key

# Deploy
eb deploy

# SSH and initialize
eb ssh
python init_security.py
exit

# Open app
eb open
```

### Google Cloud Platform (App Engine)

**app.yaml:**
```yaml
runtime: python39

env_variables:
  FLASK_ENV: 'production'
  SECRET_KEY: 'your-secret-key'
  JWT_SECRET_KEY: 'your-jwt-secret'
  ENCRYPTION_KEY: 'your-encryption-key'

handlers:
- url: /static
  static_dir: static

- url: /.*
  script: auto
```

**Deploy:**
```bash
# Install gcloud CLI
# https://cloud.google.com/sdk/docs/install

# Initialize
gcloud init

# Deploy
gcloud app deploy

# Initialize security
gcloud app ssh
python init_security.py
exit

# View app
gcloud app browse
```

## 🔐 SSL/TLS Certificate Setup

### Let's Encrypt (Free)

```bash
# Install Certbot
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal (already set up by certbot)
sudo certbot renew --dry-run
```

## 📊 Monitoring & Logging

### Application Monitoring

```python
# Add to app.py for production monitoring

import logging
from logging.handlers import RotatingFileHandler

if app.config['ENV'] == 'production':
    # File logging
    file_handler = RotatingFileHandler(
        'logs/campus_security.log',
        maxBytes=10240000,
        backupCount=10
    )
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    
    app.logger.setLevel(logging.INFO)
    app.logger.info('Campus Security System startup')
```

### Database Backups

```bash
# PostgreSQL backup script
#!/bin/bash
BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump campus_security > "$BACKUP_DIR/backup_$DATE.sql"

# Keep only last 7 days
find $BACKUP_DIR -name "backup_*.sql" -mtime +7 -delete
```

### Audit Log Monitoring

```python
# Monitor failed login attempts
from audit_service import AuditLog

failed_logins = AuditLog.query.filter_by(
    action='login_failed'
).filter(
    AuditLog.timestamp >= datetime.utcnow() - timedelta(hours=1)
).count()

if failed_logins > 10:
    # Alert admin
    send_alert("High number of failed login attempts")
```

## 🔄 Database Migration

### SQLite to PostgreSQL

```bash
# Export SQLite data
sqlite3 instance/campus_security.db .dump > dump.sql

# Import to PostgreSQL
psql campus_security < dump.sql

# Update DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost:5432/campus_security
```

## 🧪 Testing Production Setup

### Pre-Launch Tests

```bash
# 1. Verify security
python verify_security.py

# 2. Test authentication
curl -X POST https://yourdomain.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"your-password"}'

# 3. Test protected endpoint
curl https://yourdomain.com/api/entities \
  -H "Cookie: access_token_cookie=..."

# 4. Check SSL
curl -I https://yourdomain.com

# 5. Test rate limiting
for i in {1..10}; do curl https://yourdomain.com/api/auth/login; done
```

## 📈 Performance Optimization

### Production Settings

```python
# app.py production optimizations

if app.config['ENV'] == 'production':
    # Disable debug mode
    app.config['DEBUG'] = False
    
    # Use production database
    app.config['SQLALCHEMY_ECHO'] = False
    
    # Enable compression
    from flask_compress import Compress
    Compress(app)
    
    # Use Redis for rate limiting
    app.config['RATELIMIT_STORAGE_URL'] = 'redis://localhost:6379'
```

### Database Optimization

```sql
-- Add indexes for frequently queried fields
CREATE INDEX idx_entities_entity_id ON entities(entity_id);
CREATE INDEX idx_activities_entity_id ON activities(entity_id);
CREATE INDEX idx_activities_timestamp ON activities(timestamp);
CREATE INDEX idx_audit_logs_user_id ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_timestamp ON audit_logs(timestamp);
```

## 🚨 Incident Response

### Security Breach Response

1. **Immediate Actions:**
   - Disable affected user accounts
   - Rotate all secrets (SECRET_KEY, JWT_SECRET_KEY, ENCRYPTION_KEY)
   - Review audit logs for suspicious activity
   - Notify affected users

2. **Investigation:**
   - Check audit logs: `GET /api/auth/audit-logs`
   - Review failed login attempts
   - Analyze access patterns
   - Identify compromised data

3. **Recovery:**
   - Restore from backup if needed
   - Update security measures
   - Document incident
   - Implement additional safeguards

## 📞 Support & Maintenance

### Regular Maintenance Tasks

- [ ] Review audit logs weekly
- [ ] Check failed login attempts
- [ ] Monitor disk space
- [ ] Update dependencies monthly
- [ ] Backup database daily
- [ ] Test backup restoration quarterly
- [ ] Review user accounts monthly
- [ ] Update SSL certificates (auto with Let's Encrypt)

### Health Checks

```bash
# Application health
curl https://yourdomain.com/api/health

# Database connection
python -c "from app import app, db; app.app_context().push(); print(db.engine.execute('SELECT 1').scalar())"

# Audit log size
python -c "from app import app; from audit_service import AuditLog; app.app_context().push(); print(AuditLog.query.count())"
```

## 🎯 Post-Deployment Checklist

- [ ] Application is accessible via HTTPS
- [ ] All default passwords changed
- [ ] Security verification passed
- [ ] Audit logging working
- [ ] Rate limiting active
- [ ] Database backups configured
- [ ] Monitoring set up
- [ ] SSL certificate valid
- [ ] CORS configured correctly
- [ ] Error logging working
- [ ] Performance acceptable
- [ ] Documentation updated

## 📚 Additional Resources

- [Flask Production Deployment](https://flask.palletsprojects.com/en/2.3.x/deploying/)
- [OWASP Security Guidelines](https://owasp.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [Let's Encrypt](https://letsencrypt.org/)

---

**Need Help?** Check `SECURITY_FEATURES.md` for security details or open an issue on GitHub.
