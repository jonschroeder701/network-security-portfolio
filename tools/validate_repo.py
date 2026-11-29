"""Focused text/privacy/data checks; not a universal secret scanner."""
import collections
import ipaddress
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SUFFIXES = {'.md', '.mmd', '.json', '.py', '.js', '.pac', '.ps1', '.http', '.yml', '.svg', '.dot', '.txt'}
LAB = [ipaddress.ip_network(f'10.{n}.0.0/16') for n in list(range(60, 70)) + [80, 81, 82]]
LAB += [ipaddress.ip_network(x) for x in ['192.0.2.0/24', '198.51.100.0/24',
        '203.0.113.0/24', '127.0.0.0/8', '192.168.50.0/24']]
CONSTANTS = {'0.0.0.0', '10.0.0.0', '172.16.0.0', '192.168.0.0', '100.64.0.0',
             '255.0.0.0', '255.240.0.0', '255.255.0.0', '255.255.255.0', '255.192.0.0'}
VERSIONS = {'17.1.3.2', '17.1.1.4', '17.1.2.2', '5.9.1.10', '6.5.4.15'}
# Explicit software/ROM/SafeMode values reviewed in the October 21 source audit.
# These dotted release strings are not network addresses.
VERSIONS |= {'17.10.6.1', '18.7.4.0', '5.0.4.5', '5.0.5.6', '5.6.2.2',
             '6.2.3.12', '6.5.4.11', '6.5.4.13', '6.5.4.4'}
IP = re.compile(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])')
SECRET_PATTERNS = [
    r'-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----',
    r'\bAKIA[A-Z0-9]{16}\b', r'\bgh[pousr]_[A-Za-z0-9]{20,}\b',
    r'\beyJ[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}\b',
    r'\b(?:libfile_|file_)[a-f0-9]{24,}\b', r'\b(?:CHG|CTASK)\d{6,}\b',
    r'(?i)\b(?:password|passwd|api[_-]?key|shared[_-]?secret)\s*[:=]\s*["\'][^"\']{8,}["\']',
]


def text_findings(text):
    errors = []
    for value in set(IP.findall(text)):
        if value in CONSTANTS or value in VERSIONS: continue
        try: address = ipaddress.ip_address(value)
        except ValueError:
            errors.append('invalid IPv4-shaped value'); continue
        if not any(address in network for network in LAB):
            errors.append('address outside synthetic register')
    if any(re.search(pattern, text) for pattern in SECRET_PATTERNS):
        errors.append('potential secret or private record identifier')
    for host in re.findall(r'https?://([A-Za-z0-9][A-Za-z0-9.-]*)', text):
        # Permit only explicit public upstream documentation for publication
        # and sensitive-data cleanup. Reject other non-example endpoints.
        approved_public_docs = {'docs.github.com', 'support.github.com'}
        if host not in approved_public_docs and host != 'example.net' and not host.endswith('.example.net'):
            errors.append('unapproved literal URL')
    return sorted(set(errors))


def network_findings(document):
    errors = []; networks = {}; vlan_ids = set()
    for row in document['networks']:
        if row['id'] in networks: errors.append('duplicate network ID')
        subnet = ipaddress.ip_network(row['prefix'], strict=True)
        if any(subnet.overlaps(n) for n in networks.values()):
            errors.append('overlapping configured example networks')
        networks[row['id']] = subnet
        if row['vlan'] in vlan_ids: errors.append('duplicate fixture VLAN')
        vlan_ids.add(row['vlan'])
        if row['gateway'] is not None:
            ip = ipaddress.ip_address(row['gateway'])
            if ip not in subnet or ip in {subnet.network_address, subnet.broadcast_address}:
                errors.append('gateway not a usable subnet address')
    names, addresses = set(), set()
    gateways = {x['gateway'] for x in document['networks'] if x['gateway'] is not None}
    for host in document['hosts']:
        ip = ipaddress.ip_address(host['address']); subnet = networks.get(host['network'])
        if subnet is None or ip not in subnet or ip in {subnet.network_address, subnet.broadcast_address}:
            errors.append('host outside usable assigned subnet')
        if host['name'] in names or host['address'] in addresses or host['address'] in gateways:
            errors.append('duplicate host or host/gateway address')
        names.add(host['name']); addresses.add(host['address'])
        if not host['name'].endswith('.example.net'): errors.append('hostname outside example domain')
    return errors


def diagram_findings(text):
    """Validate only the deliberately small flowchart syntax used here."""
    lines = [x.strip() for x in text.strip().splitlines() if x.strip()]
    if not lines or lines[0] != 'flowchart TD': return ['expected flowchart TD']
    defined, referenced = {}, set(); errors = []
    for line in lines[1:]:
        for name, label in re.findall(r'(\w+)\["([^"\n]+)"\]', line):
            if name in defined and defined[name] != label: errors.append('conflicting node labels')
            defined[name] = label
        simple = re.sub(r'\["[^"\n]+"\]', '', line)
        simple = re.sub(r'\|"[^"\n]+"\|', '', simple)
        simple = re.sub(r'-\.\s*"[^"\n]+"\s*\.->', '-->', simple)
        match = re.fullmatch(r'(\w+)\s*(?:-->|<-->)\s*(\w+)', simple)
        if not match: errors.append('unsupported or malformed diagram line')
        else: referenced.update(match.groups())
    if referenced - defined.keys(): errors.append('diagram references undefined node')
    return errors


def anchors(text):
    result, counts = set(), collections.Counter()
    for heading in re.findall(r'^#{1,6}\s+(.+)$', text, re.M):
        base = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        n = counts[base]; counts[base] += 1; result.add(base + (f'-{n}' if n else ''))
    return result


def validate(root=ROOT):
    errors = []; checked = 0
    source_catalog = json.loads((root / 'portfolio-manifest.json').read_text())
    source_project_dirs = {p['path'].split('/')[1] for p in source_catalog['projects']}
    for path in sorted(root.rglob('*')):
        rel = path.relative_to(root)
        if any(x in {'.git', '__pycache__', 'Archived@'} for x in rel.parts): continue
        # The merged Azure lab includes original screenshots/exports and a separate
        # documentation provenance model. Do not misclassify real lab addresses
        # using the synthetic-only register for the professional case fixtures.
        if len(rel.parts) >= 2 and rel.parts[0] == 'projects' and rel.parts[1] == '01-AZURE_LAB':
            continue
        # Auxiliary narrative cases are preserved separately from the P01-P42
        # synthetic fixture registry; the source-aware public audit is distinct.
        if len(rel.parts) >= 2 and rel.parts[0] == 'projects' and rel.parts[1] not in source_project_dirs:
            continue
        if path.is_symlink(): errors.append(f'{rel}: symlink prohibited'); continue
        if not path.is_file(): continue
        if path.name != '.gitignore' and path.suffix not in SUFFIXES:
            # Source diagrams, PNG evidence, worksheets and binary attachments
            # require separate format-specific inspection; skip, do not parse UTF-8.
            continue
        text = path.read_text(encoding='utf-8'); checked += 1
        if path.suffix == '.svg':
            import xml.etree.ElementTree as ET
            try: text = ' '.join(ET.fromstring(text).itertext())
            except ET.ParseError: errors.append(f'{rel}: invalid SVG XML')
        errors += [f'{rel}: {e}' for e in text_findings(text)]
        if path.suffix == '.json':
            try: json.loads(text)
            except json.JSONDecodeError: errors.append(f'{rel}: invalid JSON')
        if path.suffix == '.md':
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', text):
                if re.match(r'^[a-z]+:', target): continue
                name, _, anchor = target.partition('#')
                dest = (path.parent / unquote(name)).resolve() if name else path
                if not dest.is_relative_to(root.resolve()) or not dest.is_file():
                    errors.append(f'{rel}: broken or escaping link: {target}')
                elif anchor and dest.suffix == '.md' and unquote(anchor) not in anchors(dest.read_text()):
                    errors.append(f'{rel}: missing anchor: {target}')
            for diagram in re.findall(r'```mermaid\n(.*?)```', text, re.S):
                errors += [f'{rel}: {e}' for e in diagram_findings(diagram)]
        if path.suffix == '.mmd':
            # Only paired source/document diagrams participate in the deliberately
            # narrow flowchart-TD validator. Standalone reference diagrams
            # (including the original top-level LR/TB summaries) do not have
            # a sibling .md and cannot be validated by this grammar.
            companion = path.with_suffix('.md')
            if companion.is_file():
                errors += [f'{rel}: {e}' for e in diagram_findings(text)]
                if text.strip() not in companion.read_text(encoding='utf-8'):
                    errors.append(f'{rel}: diagram source/document mismatch')
    manifest = json.loads((root / 'portfolio-manifest.json').read_text())
    projects = manifest['projects']; ids = {x['id'] for x in projects}
    if len(projects) != manifest['project_count'] or ids != {f'P{i:02}' for i in range(1, manifest['project_count'] + 1)}:
        errors.append('project coverage does not match P01–P42')
    for p in projects:
        for name in ['README.md', 'architecture.md', 'architecture.mmd', 'architecture.svg', 'architecture.dot', 'documentation.md', 'runbook.md', 'evidence.md', 'technical-notes.md']:
            if not (root / p['path'] / name).is_file(): errors.append(f"{p['id']}: missing {name}")
    ledger = json.loads((root / 'evidence/service-change-ledger.json').read_text()); rows = ledger['records']
    if len(rows) != 439 or {r['record_id'] for r in rows} != {f'SC{i:04}' for i in range(1, 440)}:
        errors.append('ledger unique ID/count mismatch')
    if 'subject' in ledger: errors.append('public ledger must not include subject identity')
    if any(set(r['project_ids']) - ids for r in rows): errors.append('unknown project tag')
    roles = collections.Counter(role for r in rows for role in r['personal_roles_supported'])
    if dict(roles) != {'Change creator': 243, 'Change assignee': 216, 'Implementation task assignee': 209}:
        errors.append('role-count mismatch')
    if sum(r['evidence']['distinct_personal_work_note_events'] for r in rows) != 330:
        errors.append('work-note count mismatch')
    if sum('Canceled' in r['evidence']['workflow_states_observed_not_final_status'] for r in rows) != 22:
        errors.append('cancellation count mismatch')
    rendered_ids = []
    for path in (root / 'evidence/months').glob('*.md'):
        rendered_ids += re.findall(r'^## (SC\d{4})$', path.read_text(), re.M)
    if collections.Counter(rendered_ids) != collections.Counter(r['record_id'] for r in rows):
        errors.append('monthly ledger omitted or duplicated a record')
    errors += network_findings(json.loads((root / 'resources/examples/network-intent.json').read_text()))
    return checked, errors


if __name__ == '__main__':
    count, errors = validate()
    if errors: print('\n'.join(errors)); raise SystemExit(1)
    print(f'PASS: {count} scoped source text files; synthetic checks, links, diagrams, 42 numbered projects and 439 change records. Archive, Azure evidence, binary metadata and Git history require separate review.')
