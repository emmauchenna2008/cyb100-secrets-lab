# IAM Credential Categories and Exposure Risks

| Category | Example | IAM Impact if Exposed |
|---|---|---|
| API Keys | sk_live_abc123 | Attacker can call APIs as you, incur charges, steal data |
| Database Passwords | DB_PASS=SuperSecret99 | Full read/write access to all database records |
| Private Keys (.pem) | AWS EC2 SSH key | Remote shell access to cloud servers |
| OAuth Tokens | ghp_abc123token | Access to GitHub repos, actions, org settings |
| Cloud Access Keys | AKIAIOSFODNN7EXAMPLE | Full AWS account control, create resources, delete data |
| Service Account Credentials (.p12) | firebase-admin.p12 | Backend admin access to all Firebase services |ss