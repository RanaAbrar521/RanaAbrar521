"""Offline, privacy-minimized endpoint support triage."""
import argparse
import json
from pathlib import Path

RULES = {
    'disk_free_pct': ('Low disk space', 'Check storage usage; obtain approval before removing files.', 'Desktop support'),
    'memory_used_pct': ('High memory usage', 'Inspect Task Manager and reproduce the reported slowdown.', 'Desktop support'),
    'dns_ok': ('DNS resolution failed', 'Check configured DNS, adapter connectivity and approved resolver reachability.', 'Network support'),
    'tcp_ok': ('Application port unreachable', 'Check VPN, routing, firewall policy and service availability; do not disable controls.', 'Network support'),
    'spooler_running': ('Print spooler stopped', 'Check service status and print queue; request approval before restarting.', 'Desktop support'),
    'vpn_connected': ('VPN not connected', 'Confirm VPN is required, check client status and authentication; never reset credentials without verification.', 'Network support'),
}

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError('Snapshot must be an object')
    findings = []
    for key, (title, action, team) in RULES.items():
        if key == 'vpn_connected' and data.get('vpn_required') is not True:
            continue
        value = data.get(key)
        numeric = key.endswith('_pct')
        valid = (type(value) in (int, float) and 0 <= value <= 100) if numeric else type(value) is bool
        if not valid:
            status = 'unknown'
        elif key == 'disk_free_pct':
            status = 'high' if value < 5 else 'warning' if value < 15 else 'pass'
        elif key == 'memory_used_pct':
            status = 'warning' if value >= 90 else 'pass'
        else:
            status = 'pass' if value else 'warning'
        findings.append(dict(check=key, status=status, observed=value if valid else None,
                             title=title if status in ('warning','high') else ('Evidence unavailable' if status=='unknown' else 'Check passed'),
                             action=action if status in ('warning','high') else ('Collect valid evidence and retry.' if status=='unknown' else 'None'), team=team))
    return findings

def render(findings):
    order = {'high':0,'warning':1,'unknown':2,'pass':3}
    lines = ['# Endpoint support ticket notes', '', 'Automated observations; technician verification required.', '']
    for f in sorted(findings,key=lambda x:order[x['status']]):
        lines.extend([f"- **{f['status'].upper()} | {f['check']}**: {f['title']} (observed: {f['observed']})", f"  - Next step: {f['action']} | Queue: {f['team']}"])
    return '\n'.join(lines)+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot',type=Path)
    parser.add_argument('--format',choices=['markdown','json'],default='markdown')
    args=parser.parse_args()
    try:
        findings=analyze(json.loads(args.snapshot.read_text(encoding='utf-8-sig')))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(findings,indent=2) if args.format=='json' else render(findings),end='\n')

if __name__=='__main__':
    main()
