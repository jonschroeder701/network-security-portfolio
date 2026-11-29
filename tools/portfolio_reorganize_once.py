"""One-time, guarded reorganization after numbering projects 01-50.
Preserves exact pre-edit files under Archived@/organization-2026-11-29/.
Never rewrites Git history and never moves unredacted Azure material.
"""
from __future__ import annotations
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import unquote, quote

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
ARCHIVE_PREFIX = "Archived@/organization-2026-11-29/"
ALIASES = {
    "projects/AZURE_LAB": "projects/01-AZURE_LAB",
    "projects/01-firewall-hardware-refresh": "projects/03-firewall-hardware-refresh",
    "projects/03-management-plane-migration": "projects/08-management-plane-migration",
    "projects/08-prisma-egress-api": "projects/43-prisma-egress-api",
    "projects/application-delivery": "projects/44-application-delivery",
    "projects/application-delivery-waf": "projects/45-application-delivery-waf",
    "projects/enterprise-access-and-wireless": "projects/46-enterprise-access-and-wireless",
    "projects/firewall-policy-cleanup": "projects/47-firewall-policy-cleanup",
    "projects/palo-alto-datacenter-refresh": "projects/48-palo-alto-datacenter-refresh",
    "projects/remote-access-identity-cutover": "projects/49-remote-access-identity-cutover",
    "projects/voice-firewall-discovery": "projects/50-voice-firewall-discovery",
}
FOLDERS = {
    "examples/": "resources/examples/",
    "templates/": "resources/templates/",
    "diagrams/": "resources/diagrams/",
}
SINGLES = {
    "IT_Project_Diagram_Atlas.pdf": "resources/diagrams/IT_Project_Diagram_Atlas.pdf",
}
RETIRED = {"work.gitignore", "tools/azure_archive_curate.py"}
SCRIPT = "tools/portfolio_reorganize_once.py"
WORKFLOW = ".github/workflows/one_time_reorg.yml"
MD = chr(96)
STRINGS = {".md", ".json", ".yml", ".yaml", ".py", ".js", ".ps1", ".sh",
           ".pac", ".mmd", ".dot", ".svg", ".txt", ".http", ".gitignore"}
LINK = re.compile(r"(!?\[[^\]\n]*\]\()([^\)\n]+)(\))")
OTHER_URL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)

def git_paths():
    result = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    return [x.decode("utf-8") for x in result.split(b"\0") if x]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def remap(path):
    for old,new in sorted(ALIASES.items(), key=lambda item: -len(item[0])):
        if path == old or path.startswith(old + "/"):
            return new + path[len(old):]
    for old,new in FOLDERS.items():
        if path.startswith(old):
            return new + path[len(old):]
    return SINGLES.get(path,path)

def safe_text(path):
    try:
        return path.read_bytes().decode("utf-8-sig")
    except UnicodeDecodeError:
        return None

def reltarget(from_path, to_path):
    return posixpath.relpath(to_path, posixpath.dirname(from_path) or ".")

def rebase_links(text, final_path, old_path):
    def one(match):
        before, url, after = match.groups()
        if OTHER_URL.match(url) or url.startswith("#"):
            return match.group(0)
        if url.startswith("<") and url.endswith(">"):
            url = url[1:-1]
        # URLs with display titles are not used in the active source set.
        pathpart, sharp, anchor = url.partition("#")
        if not pathpart:
            return match.group(0)
        decoded = unquote(pathpart).split("?",1)[0]
        old_dest = posixpath.normpath(posixpath.join(posixpath.dirname(old_path),decoded))
        if old_dest.startswith("../"):
            return match.group(0)
        new_dest = remap(old_dest)
        # Existing directory links should land on a browsable README.
        if (ROOT / new_dest).is_dir() and (ROOT / new_dest / "README.md").is_file():
            new_dest += "/README.md"
        relative = reltarget(final_path,new_dest)
        if url.endswith("/") and (ROOT / new_dest).is_dir():
            relative += "/"
        href = quote(relative, safe="/@._-~") + (sharp + anchor if sharp else "")
        return before + href + after
    return LINK.sub(one,text)

def update_inline_paths(text):
    # Explicit path strings outside Markdown links, e.g. runbook code fences.
    for old,new in sorted(ALIASES.items(), key=lambda item: -len(item[0])):
        text = text.replace(old + "/",new + "/")
        text = re.sub(re.escape(old) + r"(?=¤|['\s)\],])",new,text)
    for old,new in FOLDERS.items():
        text = re.sub(r"(?<![A-Za-z0-9_./-])" + re.escape(old),
                      new,text)
    return text

def content_set(path, value):
    p=ROOT / path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(value.replace("¤",MD),encoding="utf-8")

def make_root():
    return """# Network Security Engineering Portfolio

Senior Network Engineer specializing in enterprise firewall platforms, security policy, secure application delivery, routing, data-center availability, and cloud networking. This portfolio contains **sanitized professional case studies**, firsthand **Azure lab work**, supporting design examples, and evidence-aware validation notes.

## Featured projects

| Project | Technical focus |
| --- | --- |
| [01 · Azure Network Security & Hybrid Networking Lab](projects/01-AZURE_LAB/README.md) | Hands-on hub-and-spoke, UDR/NVA, NSGs, private storage, managed identity, VPN/BGP, and four curated validation screenshots |
| [02 · Panorama configuration reconciliation](projects/02-panorama-configuration-reconciliation/README.md) | Local-to-Panorama object/template migration and zero-downtime validation |
| [03 · Palo Alto PA-3440 hardware refresh](projects/03-firewall-hardware-refresh/README.md) | Eight replacement appliances, HA and cutovers across two data centers with zero downtime |
| [14 · Firewall rule cleanup scripting](projects/14-panorama-cleanup-scripting/README.md) | Approximately 2,000-rule scripted subset within a broader approximately 10,000-rule review |
| [20 · Container platform network rollout](projects/20-container-platform-network-rollout/README.md) | VLANs, SVIs, ingress testing, segmentation and network handoff |
| [22 · Application/API network engineering](projects/22-application-api-network/README.md) | DNS, F5 LTM/Advanced WAF, application paths and test boundaries |
| [44 · Agentic AP and BeOnPay](projects/44-application-delivery/README.md) | Two distinct successful IGT application delivery/validation initiatives |
| [48 · Separate Palo Alto data-center refresh](projects/48-palo-alto-datacenter-refresh/README.md) | Independent PA-3200 to PA-5400-family refresh with zero downtime |

**[Browse all 50 numbered project folders](projects/README.md)**. Numbered folders are presented in display order; original **P01–P42 source workstream IDs** remain unchanged for the historical evidence ledger and do not always equal the folder number.

## Explore the portfolio

- [Technical reading guide](docs/REVIEW_GUIDE.md) and [skills-to-project index](docs/SKILLS_INDEX.md)
- [Architecture atlas](docs/DIAGRAM_ATLAS.md) and [repository navigation guide](docs/REPOSITORY_STRUCTURE.md)
- [Engineering evidence and change records](evidence/README.md)
- [Shared synthetic examples, documentation templates and reference diagrams](resources/README.md)
- [Offline validation tools](tools/README.md) and [automated tests](tests/README.md)
- [Source attribution and publication safeguards](docs/OWNERSHIP.md) · [Security status](docs/SECURITY_REVIEW.md)
- [Preserved previous versions](Archived@/README.md)

## Scope, ethics, and reliability

Professional case studies are reconstructed from engineering records and separate author-confirmed outcome clarifications; they distinguish completed work from planning, participation, and unresolved follow-up. Sample code and diagrams are synthetic explanations, **not production exports**. The personal Azure lab uses a Linux forwarding VM—not a Palo Alto VM-Series implementation. Selected Azure screenshots have been sanitized; the unredacted originals are held only in an encrypted archive under ¤Archived@¤ with a separately retained private key.

The historical source workstream inventory contains **42 identifiers** and **439** selected change records; these are not claims of 42 deployments or 439 individually completed implementations. The portfolio contains **50 numbered directories**, including a personal lab, related narratives, and separate projects. The relationship between folder numbers and historical source IDs is documented in the [project catalog](projects/README.md).

The public ¤Archived@¤ directory is not a private GitHub folder. Previously sensitive Azure evidence may persist in older GitHub pull-request references pending GitHub Support review; see the [support handoff](docs/GITHUB_SUPPORT_PURGE.md).

## Contributing and maintenance

[Contributor guidelines](CONTRIBUTING.md) · [Publishing procedure](docs/PUBLISHING.md) · [Repository structure and path conventions](docs/REPOSITORY_STRUCTURE.md)
"""

def build_index(manifest):
    bypath={e["path"]:e for e in manifest["projects"]}
    dirs=sorted(p for p in (ROOT / "projects").iterdir() if p.is_dir() and re.match(r"^\d{2}-",p.name))
    if len(dirs)!=50:
        raise RuntimeError("Expected 50 numbered project folders, found "+str(len(dirs)))
    lines=[
        "# All 50 numbered portfolio projects",
        "",
        "[Portfolio home](../README.md) · [Reading guide](../docs/REVIEW_GUIDE.md) · [Project status corrections](../docs/STATUS_CORRECTIONS.md)",
        "",
        "The two-digit prefix controls **GitHub alphabetical browsing order**. The historical work-inventory labels **P01–P42** are separate provenance identifiers: some original workstreams were moved to different display numbers. Those IDs remain unchanged in the 439-record evidence ledger. **50 folders is not 50 independently completed deployments.**",
        "",
        "| Folder | Case study | Historical source ID | Status / evidence boundary |",
        "| ---: | --- | --- | --- |",
    ]
    for path in dirs:
        rel="projects/"+path.name
        content=safe_text(path/"README.md") or ""
        heading=next((l.removeprefix("# ").strip() for l in content.splitlines() if l.startswith("# ")),path.name)
        heading=re.sub(r"^P\d{2}\s*[—:-]\s*","",heading)
        if path.name=="01-AZURE_LAB":
            title="Azure Network Security & Hybrid Networking Lab"
            status="Hands-on personal lab; optional modules and concept designs labeled separately"
        else:
            meta=bypath.get(rel)
            title=(meta or {}).get("title") or heading
            status=(meta or {}).get("status") or "Read the case study for supported outcome and limitations"
        source=bypath.get(rel,{}).get("id","—")
        n=path.name[:2]
        lines.append("| "+n+" | ["+title+"]("+path.name+"/README.md) | "+source+" | "+status+" |")
    lines.extend([
        "",
        "## How to interpret the numbers",
        "",
        "- ¤03-firewall-hardware-refresh¤ is original source **P01**, not source P03.",
        "- ¤08-management-plane-migration¤ is original source **P03**, not source P08.",
        "- ¤43-prisma-egress-api¤ is original source **P08**, not an extra eighth entry.",
        "- ¤01-AZURE_LAB¤ is an independent personal lab and has **no historical change-ledger project ID**.",
        "",
        "The [machine-readable manifest](../portfolio-manifest.json) preserves the 42 original source workstreams and now points to their actual folder locations. Other numbered folders contain supplemental engineering narratives, related phases, or distinct projects; do not add their outcomes to historical IDs without checking attribution.",
        "",
        "## Previous narrative versions",
        "",
        "Four previously overlapping case studies were folded into their related numbered workstreams; original public files remain in [Archived@](../Archived@/README.md). See the [consolidation crosswalk](../docs/CONSOLIDATION_PLAN.md) and [status corrections](../docs/STATUS_CORRECTIONS.md). Unredacted Azure evidence is stored only in an encrypted archive and is not available as plaintext in this public repository.",
        ""
    ])
    return "\n".join(lines)

def main():
    existing=git_paths()
    baseline={}
    for name in existing:
        if name.startswith("Archived@/") and name!="Archived@/README.md":
            continue
        baseline[name]=(ROOT/name).read_bytes()
    if "projects/01-AZURE_LAB/README.md" not in baseline:
        raise RuntimeError("Numbered Azure lab not present; check current repo")
    if not (ROOT/"projects/50-voice-firewall-discovery/README.md").is_file():
        raise RuntimeError("50th project missing; abort")
    if (ROOT / "resources").exists():
        raise RuntimeError("Target resources/ already exists; no overwrite")
    if (ROOT / ARCHIVE_PREFIX).exists():
        raise RuntimeError("Archive snapshot already exists")
    moved={}
    for name in existing:
        if name.startswith("Archived@/"):
            continue
        new=remap(name)
        if new != name:
            if (ROOT/new).exists():
                raise RuntimeError("Move destination already exists: "+new)
            (ROOT/new).parent.mkdir(parents=True,exist_ok=True)
            (ROOT/name).rename(ROOT/new)
            moved[new]=name
    for name in RETIRED:
        p=ROOT/name
        if p.exists():
            p.unlink()

    # Source P IDs remain stable, only the physical paths change.
    manifest_path=ROOT/"portfolio-manifest.json"
    manifest=json.loads(manifest_path.read_text())
    if manifest["project_count"]!=42 or len(manifest["projects"])!=42:
        raise RuntimeError("Historical source manifest differs")
    for item in manifest["projects"]:
        item["path"]=remap(item["path"])
        if not (ROOT/item["path"]/"README.md").is_file():
            raise RuntimeError("Manifest points to missing project: "+item["path"])
        item["display_folder_number"]=int(item["path"].split("/")[1][:2])
        if item["id"]=="P01":
            item["status"]="Completed with zero downtime; separate PA-3440 refresh project"
        if item["id"]=="P15":
            item["status"]="Completed after IGT Entra synchronized groups with Everi Active Directory"
    manifest["display_directory_count"]=50
    manifest["source_id_note"]="P01–P42 are historical source IDs and do not necessarily match numbered folders; 01 Azure lab is not a historical source ID."
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")

    # Rebase all Markdown relative links using ORIGINAL locations and the final tree,
    # then repair inline project paths used in code fences or source references.
    changed_links=0
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.parts or "Archived@" in p.parts or p.relative_to(ROOT).as_posix() in {SCRIPT, WORKFLOW}:
            continue
        if p.suffix.lower() not in STRINGS and p.name not in {".gitignore"}:
            continue
        rel=p.relative_to(ROOT).as_posix()
        s=safe_text(p)
        if s is None:
            continue
        old=moved.get(rel,rel)
        new=rebase_links(s,rel,old) if p.suffix.lower()==".md" else s
        new=update_inline_paths(new)
        if new!=s:
            changed_links += 1
            p.write_text(new,encoding="utf-8")

    # Resolve three pre-existing Azure documentation links that were broken
    # before the folder-numbering operation; keep original snapshots archived.
    guide=ROOT/"projects/01-AZURE_LAB/Azure_Network_Security_Lab_Public_Guide.md"
    g=guide.read_text(encoding="utf-8-sig")
    g=g.replace("../architecture/hub-spoke.svg", "ARCHITECTURE/hub-spoke.svg")
    g=g.replace("../iac/network.bicep", "EVIDENCE/LAB%2012%20-%20BICEP%20IaC/network.bicep")
    guide.write_text(g,encoding="utf-8")
    blob_doc=ROOT/"projects/01-AZURE_LAB/DOCS/LAB 07 - private-storage.md"
    txt=blob_doc.read_text(encoding="utf-8-sig")
    txt=txt.replace("../scripts/readblob-managed-identity.sh", "../SCRIPTS/readblob-managed-identity.sh")
    blob_doc.write_text(txt,encoding="utf-8")

    # Preserve strong Git ignore coverage from the older auxiliary file.
    ignore=ROOT/".gitignore"
    s=ignore.read_text()
    for extra in ["# Python and local build files","__pycache__/","*.py[cod]",
                  "# Do not stage raw/private uploads or packet captures",
                  "private-*/","upload/","raw-evidence/","*.pcap","*.pcapng","*.zip"]:
        if extra not in s:
            s+="\n"+extra
    ignore.write_text(s.rstrip()+"\n")

    # Keep tests and developer tools in predictable conventional root folders.
    test=ROOT/"tests/test_examples.py"
    s=test.read_text()
    if "(ROOT / 'examples' / path)" not in s:
        raise RuntimeError("Fixture import pattern changed")
    test.write_text(s.replace("(ROOT / 'examples' / path)",
                              "(ROOT / 'resources' / 'examples' / path)"))
    pac=ROOT/"tools/test_pac.js"
    s=pac.read_text()
    if "'../examples/proxy/lab-proxy.pac'" not in s:
        raise RuntimeError("PAC example pattern changed")
    pac.write_text(s.replace("'../examples/proxy/lab-proxy.pac'",
                             "'../resources/examples/proxy/lab-proxy.pac'"))
    validator=ROOT/"tools/validate_repo.py"
    s=validator.read_text()
    s=s.replace("rel.parts[1] == 'AZURE_LAB'","rel.parts[1] == '01-AZURE_LAB'")
    s=s.replace("(root / 'examples/network-intent.json')",
                "(root / 'resources/examples/network-intent.json')")
    # Only the 42 original catalog projects belong to the source's synthetic
    # fixture register; supplemental numbered narratives are not extra P IDs.
    find="    errors = []; checked = 0\n"
    repl="    errors = []; checked = 0\n    source_catalog = json.loads((root / 'portfolio-manifest.json').read_text())\n    source_project_dirs = {p['path'].split('/')[1] for p in source_catalog['projects']}\n"
    if find not in s:
        raise RuntimeError("Validator entry point changed")
    s=s.replace(find,repl,1)
    prior="""        if len(rel.parts) >= 2 and rel.parts[0] == 'projects' and rel.parts[1] not in {'README.md'} and not re.match(r'^\\d{2}-', rel.parts[1]):
            continue"""
    modified="""        if len(rel.parts) >= 2 and rel.parts[0] == 'projects' and rel.parts[1] not in source_project_dirs:
            continue"""
    if prior not in s:
        raise RuntimeError("Validator source-project guard changed")
    s=s.replace(prior,modified)
    validator.write_text(s)
    tools=ROOT/"tools/README.md"
    s=tools.read_text()
    s=s.replace("All Python tools use the standard library and are new portfolio code.",
                "Core analysis and validation tools use the Python standard library and are new portfolio code. The optional encrypted-archive recovery helper requires the ¤cryptography¤ package.")
    s+="\n\nThe original Azure archive is recovered privately with ¤decrypt_azure_archive.py¤ and a separately held key. The one-time Azure sanitization/creation script was retired to ¤Archived@¤ so it cannot be accidentally run against the live working tree.\n"
    tools.write_text(s.replace("¤",MD))

    # Human-facing entry points.
    content_set("README.md",make_root())
    content_set("projects/README.md",build_index(manifest))
    content_set("resources/README.md","""# Shared portfolio resources

[Portfolio home](../README.md) · [All projects](../projects/README.md)

These are **reusable learning and documentation assets**, not additional completed enterprise deployments.

- [Synthetic examples and offline fixtures](examples/README.md) — PAC, egress, routing-intent, request, logging, spare inventory and merge-plan samples.
- [Reusable engineering document templates](templates/README.md) — acceptance record, change runbook, incident review and flow requirements.
- [Reference diagrams](diagrams/README.md) — two legacy conceptual flowcharts and a published PDF atlas. Detailed per-project diagrams remain beside their respective project documentation.

Technical utilities and tests remain in the repository-root [¤tools/¤](../tools/README.md) and [¤tests/¤](../tests/README.md) folders so Python/Node commands and GitHub Actions retain conventional paths. Large curated source evidence stays under [¤evidence/¤](../evidence/README.md); narrative guidance remains under [¤docs/¤](../docs/README.md).
""")
    content_set("resources/diagrams/README.md","""# Reference diagrams

[Shared resources](../README.md) · [Project diagram atlas](../../docs/DIAGRAM_ATLAS.md)

- [Data-center Palo Alto refresh scope](datacenter-refresh-scope.mmd) — high-level standalone Mermaid sequence for the PA-3200/PA-5400-family refresh.
- [Firewall policy review](firewall-policy-review.mmd) — conceptual process, separate from any proprietary topology.
- [IT Project Diagram Atlas (PDF)](IT_Project_Diagram_Atlas.pdf) — previously published reference PDF.

**The detailed current architecture diagrams are maintained with each numbered project.** This folder is a set of shared reference assets, not a replacement for project-specific diagrams or a source of production as-built information.
""")
    content_set("docs/REPOSITORY_STRUCTURE.md","""# Repository navigation and folder-number crosswalk

[Portfolio](../README.md) · [All 50 numbered folders](../projects/README.md) · [Shared resources](../resources/README.md)

## Root structure

| Location | Responsibility |
| --- | --- |
| ¤README.md¤ | Portfolio landing page and selected technical highlights |
| ¤CONTRIBUTING.md¤ | Contributor and publication guidelines |
| ¤portfolio-manifest.json¤ | Machine-readable register of the **42 historical P01–P42** workstream IDs |
| ¤.gitignore¤ | Local secret, packet-capture, Python and temporary upload exclusion rules |
| [¤projects/¤](../projects/README.md) | 50 displayed project/lab folders, numbered 01–50 |
| [¤docs/¤](README.md) | Reading guide, skills index, statuses, technical attribution and security guidance |
| [¤evidence/¤](../evidence/README.md) | Historical 439-record change ledger and monthly supporting record descriptions |
| [¤resources/¤](../resources/README.md) | Shared synthetic examples, reusable templates, reference diagrams, and PDF atlas |
| [¤tests/¤](../tests/README.md) / [¤tools/¤](../tools/README.md) | Versioned offline validation, fixture tests, PAC checks and archive recovery |
| [¤Archived@/¤](../Archived@/README.md) | Previous public documentation versions and encrypted original Azure evidence |

## Numbering versus historical evidence labels

The **directory number** controls GitHub's alphabetical presentation. Historical ¤Pxx¤ labels in the ledger refer to their original workstream IDs. For example: ¤03-firewall-hardware-refresh¤ is source P01, ¤08-management-plane-migration¤ is source P03, and ¤43-prisma-egress-api¤ is source P08. The personal Azure lab is now displayed at ¤01-AZURE_LAB¤ but does not have a historical P01 source ID.

The catalog contains **50 folders**, including separate project narratives and supporting workstreams. It does not represent 50 separately completed deployments. The source manifest's 42 IDs and 439 evidence records were not renumbered.

## Why some root folders remain separate

- ¤docs/¤ contains reader-facing explanation; ¤evidence/¤ contains the historical record and data. Combining them would obscure evidence lineage.
- ¤tools/¤ and ¤tests/¤ remain at root because they are executable, interdependent developer assets consumed by GitHub Actions.
- Diagram sources and reusable document templates now share ¤resources/¤. Project-specific network diagrams stay in their own projects to preserve local explanations and validation.
- The public ¤Archived@/¤ is **not private**; unredacted Azure source was preserved only as authenticated encrypted ciphertext with the recovery key outside GitHub.

## GitHub Desktop workflow

This organizational change uses **normal commits and a pull request**. It does **not** rewrite history or require re-cloning a clean, already up-to-date local repository. After changes merge, use **Fetch origin**, then **Pull origin** to bring the files and folder moves down. Avoid merging an older local clone that predates the previous Git history rewrite.
""")
    existing_docs=(ROOT/"docs/README.md").read_text()
    existing_docs += "\n\n[Current folder organization and numbering](REPOSITORY_STRUCTURE.md) · [Shared reusable resources](../resources/README.md)\n"
    content_set("docs/README.md",existing_docs)
    existing_examples=(ROOT/"resources/examples/README.md").read_text()
    existing_examples += "\n\n[Shared resource index](../README.md) · [Portfolio home](../../README.md)\n"
    content_set("resources/examples/README.md",existing_examples)
    existing_templates=(ROOT/"resources/templates/README.md").read_text()
    existing_templates += "\n\n[Shared resource index](../README.md)\n"
    content_set("resources/templates/README.md",existing_templates)
    contrib=(ROOT/"CONTRIBUTING.md").read_text()
    contrib += "\n\nUse [folder-number and evidence-ID guidance](docs/REPOSITORY_STRUCTURE.md) when creating project links. Shared templates/examples reside under [¤resources/¤](resources/README.md); run ¤python tools/validate_repo.py¤, ¤python -m unittest discover -s tests -v¤ and ¤node tools/test_pac.js¤ before pushing. Do not force-push history for ordinary documentation moves.\n"
    content_set("CONTRIBUTING.md",contrib)
    previous_arch=(ROOT/"Archived@/README.md").read_text()
    previous_arch += "\n\n## November 2026 folder organization\n\n[Original files and SHA-256 manifest](organization-2026-11-29/ARCHIVE_MANIFEST.md) preserve every tracked file modified, moved or removed during the numbered-folder link repair and shared-resources consolidation. These copies were already public documentation and synthetic examples; no unredacted Azure exports were added.\n"
    content_set("Archived@/README.md",previous_arch)

    # Retire the one-time runner itself after preserving it under Archived@.
    tool_script=(ROOT/SCRIPT).read_bytes()
    workflow_source=(ROOT/WORKFLOW).read_bytes()
    (ROOT/SCRIPT).unlink()
    (ROOT/WORKFLOW).unlink()

    changed=[]
    for original, before in baseline.items():
        final = remap(original)
        is_removed = original in RETIRED or original in {SCRIPT,WORKFLOW}
        if is_removed: final=None
        current = (ROOT/final).read_bytes() if final is not None and (ROOT/final).is_file() else None
        if final != original or before != current:
            snap=ROOT/ARCHIVE_PREFIX/original
            snap.parent.mkdir(parents=True,exist_ok=True)
            snap.write_bytes(before)
            changed.append((original,final or "REMOVED",sha(before),len(before)))
    if (ROOT / ARCHIVE_PREFIX / SCRIPT).read_bytes()!=tool_script:
        raise RuntimeError("One-time script copy mismatch")
    if (ROOT / ARCHIVE_PREFIX / WORKFLOW).read_bytes()!=workflow_source:
        raise RuntimeError("Workflow copy mismatch")
    manifest_txt="# Repository organization: original-file manifest\n\n"
    manifest_txt+="Every changed, relocated or removed tracked file was copied **byte for byte** to ¤"+ARCHIVE_PREFIX+"<original relative path>¤. Original SHA-256 values are recorded below. These are **public** historical portfolio sources, not unredacted Azure originals.\n\n"
    manifest_txt+="| Prior path | Current path | Original SHA-256 | Original bytes |\n| --- | --- | --- | ---: |\n"
    for old,new,digest,bytesize in sorted(changed):
        manifest_txt+="| ¤"+old+"¤ | ¤"+new+"¤ | ¤"+digest+"¤ | "+str(bytesize)+" |\n"
    content_set(ARCHIVE_PREFIX+"ARCHIVE_MANIFEST.md",manifest_txt)

    # Verify every original file changed/moved/deleted has an identical archived copy.
    for old,new,digest,size in changed:
        raw=(ROOT/ARCHIVE_PREFIX/old).read_bytes()
        if sha(raw)!=digest or len(raw)!=size:
            raise RuntimeError("Archive mismatch: "+old)
    # Basic link scan; the source-aware CI validator remains authoritative.
    active_files=[p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "Archived@" not in p.parts]
    missing=[]
    for p in active_files:
        data=safe_text(p)
        if data is None:
            continue
        for m in LINK.finditer(data):
            url=m.group(2)
            if OTHER_URL.match(url) or url.startswith("#"):
                continue
            name=unquote(url.partition("#")[0])
            if not name: continue
            target=(p.parent/name).resolve()
            if not target.exists():
                missing.append((p.relative_to(ROOT).as_posix(),url))
    report={
        "display_projects":50,
        "historical_workstreams":42,
        "historical_records":439,
        "moved_files":len(moved),
        "archived_original_files":len(changed),
        "rewritten_source_files":changed_links,
        "remaining_unresolved_markdown_links":len(missing),
        "missing_preview":missing[:40],
    }
    content_set(ARCHIVE_PREFIX+"RUN_REPORT.json",json.dumps(report,indent=2))
    print("REORGANIZATION_RESULT",json.dumps(report,ensure_ascii=False))
    if missing:
        raise RuntimeError("Missing Markdown targets remain: "+json.dumps(missing[:12]))

if __name__=="__main__":
    main()
