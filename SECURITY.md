# Security Policy

## Supported Versions

Currently supported version:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in the Student Learning Efficiency Calculator, please report it responsibly.

### How to Report

**DO NOT** create a public GitHub issue for security vulnerabilities.

Instead, email details to:
- **Email**: aryhharyanto@proton.me
- **Subject**: [SECURITY] Student Learning Efficiency Calculator

### What to Include

1. Description of the vulnerability
2. Steps to reproduce
3. Potential impact
4. Suggested fix (if any)
5. Your contact information

### Response Time

- **Acknowledgment**: Within 48 hours
- **Initial Assessment**: Within 5 business days
- **Fix Timeline**: Depends on severity
  - Critical: 7 days
  - High: 14 days
  - Medium: 30 days
  - Low: Next release cycle

## Security Measures

### Current Implementation

- Input validation on all user inputs
- No external API dependencies (currently)
- No user authentication (no stored credentials)
- No database (no data persistence concerns)
- HTTPS recommended for production deployments
- CORS and XSRF protection enabled

### Best Practices for Deployment

1. **HTTPS Only**: Always use HTTPS in production
2. **Environment Variables**: Never commit secrets to repository
3. **Rate Limiting**: Implement API rate limiting when API is activated
4. **Regular Updates**: Keep dependencies updated
5. **Monitoring**: Enable error tracking and logging
6. **Access Control**: Restrict admin access appropriately

### Known Limitations

- Currently no user authentication system
- No data encryption at rest (no persistent storage)
- Rate limiting not yet implemented

## Disclosure Policy

- Security vulnerabilities will be disclosed after a fix is released
- Credit will be given to reporters (unless anonymity requested)
- CVE will be requested for critical vulnerabilities

## Security Updates

Security updates will be announced via:
- Email to registered users (when implemented)
- Changelog updates
- GitHub security advisories (if public repository)

---

**Last Updated**: January 22, 2026  
**Contact**: aryhharyanto@proton.me