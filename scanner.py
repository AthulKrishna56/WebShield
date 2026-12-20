import socket
import ssl
from urllib.parse import urlparse
import requests

SECURITY_HEADERS = {
    "Strict-Transport-Security": {
        "severity": "High",
        "description": "HSTS header is missing. Browsers may allow insecure HTTP connections.",
        "remediation": "Add 'Strict-Transport-Security: max-age=31536000; includeSubDomains' to responses.",
    },
    "Content-Security-Policy": {
        "severity": "High",
        "description": "CSP header is missing. The site has reduced defense against XSS and data injection.",
        "remediation": "Define a restrictive Content-Security-Policy header tailored to your trusted sources.",
    },
    "X-Frame-Options": {
        "severity": "Medium",
        "description": "X-Frame-Options header is missing. Pages may be vulnerable to clickjacking.",
        "remediation": "Set 'X-Frame-Options: DENY' or 'SAMEORIGIN' (or use CSP frame-ancestors).",
    },
    "X-Content-Type-Options": {
        "severity": "Low",
        "description": "X-Content-Type-Options header is missing. Browsers may MIME-sniff responses.",
        "remediation": "Add 'X-Content-Type-Options: nosniff' to all HTTP responses.",
    },
    "Referrer-Policy": {
        "severity": "Low",
        "description": "Referrer-Policy header is missing. Sensitive URL paths could leak in Referer headers.",
        "remediation": "Set 'Referrer-Policy: strict-origin-when-cross-origin' or 'no-referrer'.",
    },
}

SEVERITY_PENALTY = {"High": 20, "Medium": 10, "Low": 5, "Info": 0}


def check_tls_certificate(hostname: str, port: int = 443) -> list:
    findings = []
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                tls_version = ssock.version()
                findings.append({
                    "check": "TLS Connection",
                    "severity": "Info",
                    "description": f"Valid TLS certificate found using {tls_version}.",
                    "remediation": "Ensure TLS 1.2 or TLS 1.3 remains enforced.",
                })
                if tls_version in ("TLSv1", "TLSv1.1"):
                    findings.append({
                        "check": "Deprecated TLS Version",
                        "severity": "High",
                        "description": f"Server negotiated deprecated protocol: {tls_version}.",
                        "remediation": "Disable TLS 1.0 and 1.1; enable TLS 1.2 and TLS 1.3 only.",
                    })
                if cert and cert.get("notAfter"):
                    findings.append({
                        "check": "Certificate Expiry",
                        "severity": "Info",
                        "description": f"Certificate expires on: {cert['notAfter']}",
                        "remediation": "Renew certificates before expiration (e.g., via automated ACME/Let's Encrypt).",
                    })
    except Exception as e:
        findings.append({
            "check": "TLS Certificate Check",
            "severity": "High",
            "description": f"Could not verify TLS certificate: {str(e)}",
            "remediation": "Install a valid, CA-signed SSL/TLS certificate and verify port 443 is properly configured.",
        })
    return findings


def run_safe_scan(target_url: str) -> dict:
    if not target_url.startswith(("http://", "https://")):
        target_url = "https://" + target_url

    parsed = urlparse(target_url)
    hostname = parsed.hostname
    findings = []

    if parsed.scheme != "https":
        findings.append({
            "check": "HTTPS Enforcement",
            "severity": "High",
            "description": "Target URL uses insecure HTTP instead of HTTPS.",
            "remediation": "Redirect all HTTP traffic to HTTPS and enable HSTS.",
        })
    else:
        findings.extend(check_tls_certificate(hostname, parsed.port or 443))

    try:
        resp = requests.get(target_url, timeout=8, allow_redirects=True)
        headers = {k.lower(): v for k, v in resp.headers.items()}

        # Check security headers
        for header, meta in SECURITY_HEADERS.items():
            if header.lower() not in headers:
                findings.append({
                    "check": f"Missing {header}",
                    "severity": meta["severity"],
                    "description": meta["description"],
                    "remediation": meta["remediation"],
                })

        # Check information disclosure headers
        if "server" in headers:
            findings.append({
                "check": "Server Header Disclosure",
                "severity": "Low",
                "description": f"Server header exposes software details: {headers['server']}",
                "remediation": "Configure the web server to suppress or obscure version details in the Server header.",
            })

        # Check cookie flags
        for cookie in resp.cookies:
            if not cookie.secure:
                findings.append({
                    "check": f"Insecure Cookie: {cookie.name}",
                    "severity": "Medium",
                    "description": f"Cookie '{cookie.name}' is missing the Secure attribute.",
                    "remediation": "Set the Secure, HttpOnly, and SameSite flags on sensitive cookies.",
                })

    except requests.RequestException as e:
        findings.append({
            "check": "HTTP Connectivity",
            "severity": "High",
            "description": f"Failed to reach {target_url}: {str(e)}",
            "remediation": "Verify the target URL is reachable and authorized for scanning.",
        })

    # Calculate security score (0-100)
    score = 100
    for f in findings:
        score -= SEVERITY_PENALTY.get(f["severity"], 0)
    score = max(0, score)

    return {
        "target_url": target_url,
        "overall_score": score,
        "findings": findings,
    }