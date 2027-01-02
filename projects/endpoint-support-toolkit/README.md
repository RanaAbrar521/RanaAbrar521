# Endpoint Support Toolkit

A read-only Windows endpoint diagnostics collector and offline ticket triage utility for Tier 1/2 IT support. Demonstrates PowerShell, Python, DNS/TCP troubleshooting, Windows services, evidence-based escalation and privacy-aware automation.

## Quick demo (Python 3.11+; no dependencies)

Run these commands from this project directory.

```sh
python triage.py examples/incident.json
python triage.py examples/incident.json --format json
python -m unittest discover -s tests -v
```

The synthetic incident includes low disk space, high memory use, failed DNS and TCP checks, a stopped spooler and unavailable VPN evidence. Findings are observations, not confirmed root causes. The generated report includes recommended next steps and support queues.

## Collect on an authorized Windows 10/11 endpoint

Use Windows PowerShell 5.1 with the built-in CIM, DnsClient, NetTCPIP and VpnClient modules. Run under normal user privileges; unavailable checks are recorded as unknown. Follow local script execution policy.

```powershell
.\Collect-Endpoint.ps1 -DnsTarget example.com -TcpTarget example.com -Port 443
python triage.py snapshot.json > report.md
```

Replace example.com with an approved endpoint relevant to the ticket. For a required Windows-native VPN, add `-VpnRequired -VpnConnectionName 'Approved VPN'`. Third-party VPN state is not supported; omit the name to report unknown. The collector performs network probes only to explicitly supplied targets and makes no system changes. It writes only the requested output file (overwriting it if present). DNS and TCP failures may have multiple causes; a stopped spooler may be intentional policy. No automatic remediation or credential collection is performed.

## Support workflow

1. Confirm the user's symptom, impact, scope and authorized target.
2. Collect evidence; compare with a known-good endpoint when appropriate.
3. Generate ticket notes; review unknown checks and validate findings manually.
4. Escalate to the indicated queue or obtain approval for remediation. Confirm the fix with the user and record resolution in the ticketing system.

Disk thresholds: below 5% high, below 15% warning. Memory at or above 90% warning. These are example heuristics, not organization-specific SLA rules. A single memory reading cannot establish sustained pressure. Exit status 0 means report generation succeeded, not that endpoint checks passed.

## Privacy and validation

Output excludes usernames, hostnames, IP addresses, credentials and employer data by design. Store snapshots according to your organization's policy and never commit production data. The supplied example is synthetic. The Python analyzer is unit tested; the Windows collector requires live validation on an authorized Windows machine. CI configuration includes Python tests, a PowerShell syntax check and a Windows integration smoke test using a temporary loopback TCP listener, live disk and memory readings, snapshot schema validation and analyzer execution. Run the smoke test on an authorized Windows system with Python installed: `powershell -File tests/Windows-Smoke.ps1`. The smoke test does not establish that external DNS, VPN or physical printer connectivity works. Consult CI for Windows execution results.

AI assistance was used to develop this portfolio project. Review the code and reproduce the demo before presenting it in interviews.
