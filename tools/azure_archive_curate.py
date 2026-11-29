"""Securely archive the entire original Azure lab and publish selected redacted image evidence."""
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import unquote
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
AZURE = ROOT / "projects" / "AZURE_LAB"
EVIDENCE = AZURE / "EVIDENCE"
PUBLIC = AZURE / "PUBLIC_EVIDENCE"
ARCHIVE = ROOT / "Archived@" / "azure-originals-encrypted"
PUBLIC_KEY = """-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEAsat6dFsVGWfytN3lqf6J
Xt+3e4jbRFXX8KC4Vn2Wc72l+/hzInBnXOqVCTE19eyO/6gnL2ntNLh0lyJoc/ae
KpCWBNow72mOPnayRdQoMYpOWTBX7YWLHj3K3Q6/pWQrp72RZ0TVLJk01tT9rhGU
7s0d9POSPbMBl2sIVp9ipGHL+cgfISi8CT+Xm0XDtShFPgNiwkimrRYu6UrYgC8C
Hu1Zouzy+KVabPbYP6UtIyPCBgP9WEOMgL2cwtqWtBIOlG6kSeBPmoJPgRBBiSl8
hYnobo/vJryeTEhvoFlPexEPE7XwNpqm1u5wkNr35RBRgeryZ85ZiW4OhdrUL5/R
dL384tY4avtEU+iC7a5AmgToawIcdyjeo/4sh7+zUjYtVqljsm5N+r5VtIvmgzpt
uG9GzS5TsNI3/7gRn+KMxBL4Th+48O4U57foOKIhSp9FlSFy+psVQ79/vMUxpFPz
ZIoQWdZrfQoDp2kcKt0ni62N0lNvYstJUTmAFejfcPcdAgMBAAE=
-----END PUBLIC KEY-----"""
REMOVE_TYPES = {".png", ".json", ".csv", ".xlsx", ".docx", ".pdf", ".drawio"}
CHOSEN = [
  ("LAB 07 - BLOB STORAGE/AZURE_LAB_RETRIEVE_BLOB_FROM_VM_WITHOUT_PRINTING_TOKEN.PNG",
   "01-blob-managed-identity.png", "Private Blob read via managed identity: HTTP 200",
   "48d092ae6f971b9729eca06046636e43125c925c"),
  ("LAB 08 - AZURE FIREWALL/AZURE_LAB_APP_CONNECTIVITY_SUCCESS_8080.PNG",
   "02-application-tcp8080.png", "Application response following Azure Firewall exercise",
   "833a94f50094f8730894ab73f727de9fb1f4e50e"),
  ("LAB 09 - VPN GATEWAY/AZURE_LAB_VPN_GATEWAY_IPSEC_AND_BGP_VERIFICATION.PNG",
   "03-vpn-bgp-peer-state.png", "VPN/BGP connected peer state; control plane only",
   "26b0b89a68a82c998b420978d6c0143440d44840"),
  ("LAB 11 - LOAD BALANCER/AZURE_LAB_DAY11_LOAD_BALANCER_TESTING_1.PNG",
   "04-load-balancer-sample.png", "Backend reachability and selected 30-request sample",
   "d103c67717a84085a218caf430881c9c2c4305e0")
]

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def git_blob(data):
    return hashlib.sha1(("blob " + str(len(data)) + "\x00").encode() + data).hexdigest()

def main():
    if not EVIDENCE.is_dir() or ARCHIVE.exists() or PUBLIC.exists():
        raise RuntimeError("Unexpected source or destination; refusing overwrite")
    originals = sorted(p for p in AZURE.rglob("*") if p.is_file())
    old = sorted(p for p in EVIDENCE.rglob("*") if p.is_file())
    png = [p for p in old if p.suffix.lower() == ".png"]
    if len(old) != 315 or len(png) != 303 or len(originals) < 340:
        raise RuntimeError("Baseline inventory mismatch; refusing removal")
    for src, name, title, expected in CHOSEN:
        if git_blob((EVIDENCE / src).read_bytes()) != expected:
            raise RuntimeError("Reviewed image contents changed: " + src)

    with tempfile.TemporaryDirectory() as td:
        bundle = Path(td) / "complete-pre-cleanup-git-history.bundle"
        subprocess.run(["git", "bundle", "create", str(bundle), "--all"],
                       cwd=ROOT, check=True, capture_output=True)
        subprocess.run(["git", "bundle", "verify", str(bundle)],
                       cwd=ROOT, check=True, capture_output=True)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as zf:
            manifest = []
            for source in originals:
                name = source.relative_to(ROOT).as_posix()
                raw = source.read_bytes()
                zf.writestr(name, raw)
                manifest.append({"path": name, "sha256": sha256(raw), "bytes": len(raw)})
            zf.write(bundle, "pre-cleanup-history/complete-pre-cleanup-git-history.bundle")
            zf.writestr("pre-cleanup-history/file-sha256.json",
                        json.dumps(manifest, indent=2))
        plain = buf.getvalue()
    with zipfile.ZipFile(io.BytesIO(plain), "r") as check:
        if check.testzip() is not None:
            raise RuntimeError("Original ZIP failed integrity check")
        if len([p for p in check.namelist() if p.startswith("projects/AZURE_LAB/")]) != len(originals):
            raise RuntimeError("Encrypted ZIP inventory mismatch")
    public_key = serialization.load_pem_public_key(PUBLIC_KEY.encode())
    aes_key, nonce = os.urandom(32), os.urandom(12)
    wrapped = public_key.encrypt(
        aes_key, padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                              algorithm=hashes.SHA256(), label=None))
    aad = b"network-security-portfolio|azure-evidence|v1"
    encrypted = AESGCM(aes_key).encrypt(nonce, plain, aad)
    if AESGCM(aes_key).decrypt(nonce, encrypted, aad) != plain:
        raise RuntimeError("Archive encryption self-check failed")
    blob = b"NSPARCHIVE1" + nonce + len(wrapped).to_bytes(2, "big") + wrapped + encrypted
    ARCHIVE.mkdir(parents=True)
    (ARCHIVE / "azure-originals-and-history.zip.aesgcm").write_bytes(blob)
    (ARCHIVE / "manifest.json").write_text(json.dumps({
       "format": "NSPARCHIVE1, RSA-3072 OAEP SHA256, AES-256 GCM",
       "original_azure_file_count": len(originals),
       "evidence_file_count": len(old),
       "evidence_png_count": len(png),
       "original_history_bundle_included": True,
       "encrypted_bytes": len(blob),
       "encrypted_sha256": sha256(blob)
    }, indent=2) + "\n")
    (ARCHIVE / "README.md").write_text(
       "# Encrypted original Azure source and Git history\n\n"
       "This public folder holds strongly encrypted, authenticated ciphertext, "
       "not unredacted readable Azure evidence. The encrypted ZIP includes "
       "all original Azure lab files (including the 304 PNG images), original "
       "JSON/Office/PDF exports, and a complete pre-cleanup Git history bundle. "
       "Every original file is preserved with SHA256 in an encrypted inventory.\n\n"
       "The RSA private decryption key was provided privately to the owner. "
       "NEVER commit it, the decrypted ZIP, or an unredacted source image to "
       "the public repo. Without the key the backup cannot be recovered.\n\n"
       "To restore, install cryptography and use the "
       "tools/decrypt_azure_archive.py script with your private key. "
       "Old GitHub commit/PR URLs and external copies require separate remediation.\n")
    PUBLIC.mkdir(parents=True)
    indexed = []
    for source, name, title, expected in CHOSEN:
        with Image.open(EVIDENCE / source) as original:
            im = Image.new("RGB", original.size, (0,0,0))
            im.paste(original.convert("RGB"))
        pixels = im.load()
        w, h = im.size
        green_rows = set()
        for y in range(h):
            hits = 0
            for x in range(min(w,75)):
                r,g,b = pixels[x,y]
                if g > 105 and g > 1.4*r and g > 1.25*b:
                    hits += 1
            if hits >= 3:
                green_rows.add(y)
        draw = ImageDraw.Draw(im)
        for y in sorted(green_rows):
            draw.rectangle((0,max(0,y-2),min(w,80),min(h-1,y+2)),fill=(0,0,0))
        im.save(PUBLIC / name,format="PNG",optimize=True)
        indexed.append((name,title))
    (PUBLIC / "README.md").write_text(
       "# Curated, sanitized Azure screenshots\n\n"
       "Four evidence screenshots were visually checked before selection. "
       "The selected originals did not display known tenant, account, "
       "subscription, or billing identifiers. Each image is re-encoded without "
       "original metadata; the local shell username was masked by pixel removal. "
       "These show historic lab observations, not a current cloud status check.\n\n"
       "| Image | What it demonstrates |\n| --- | --- |\n"
       + "\n".join("| [View](" + a + ") | " + b + " |" for a,b in indexed)
       + "\n\nAll original screenshots and exports are recoverable from "
       "the encrypted source archive at "
       "../../../Archived@/azure-originals-encrypted/README.md, "
       "using the separately held private key.\n",encoding="utf-8")
    removed = set()
    for candidate in list(EVIDENCE.rglob("*")):
        if candidate.is_file() and candidate.suffix.lower() in REMOVE_TYPES:
            removed.add(candidate.resolve())
            candidate.unlink()
    extra = AZURE / "ARCHITECTURE/AZURE_LAB_AZURE_FIREWALL_ARCHITECTURE.PNG"
    if not extra.is_file():
        raise RuntimeError("Expected architecture PNG absent")
    removed.add(extra.resolve())
    extra.unlink()
    fixed = 0
    for doc in ROOT.rglob("*.md"):
        if "Archived@" in doc.parts or ".git" in doc.parts:
            continue
        try:
            content = doc.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            # Some imported historical .md artifacts are UTF-16 (with a BOM).
            # Leave these untouched instead of mistaking their bytes for UTF-8.
            continue
        destination = os.path.relpath(PUBLIC / "README.md",doc.parent).replace(os.sep,"/")
        def fix(match):
            nonlocal fixed
            label, url = match.groups()
            if url.lower().startswith(("https:", "http:", "mailto:")):
                return match.group(0)
            target = unquote(url.split("#")[0].split("?")[0])
            dst = (doc.parent / target).resolve() if target else doc.resolve()
            if dst not in removed:
                return match.group(0)
            fixed += 1
            caption = label.removeprefix("!").strip("[]") or "Original evidence"
            return "[" + caption + " — curated selection](" + destination + ")"
        out = re.sub(r"(!?\[[^\]]*\])\(([^)\n]+)\)",fix,content)
        if out != content:
            doc.write_text(out,encoding="utf-8")
    (EVIDENCE / "README.md").write_text(
      "# Original Azure evidence archived securely\n\n"
      "[Curated screenshots](../PUBLIC_EVIDENCE/README.md) | "
      "[Encrypted originals](../../../Archived@/azure-originals-encrypted/README.md)\n\n"
      "The raw Azure screenshots and exported JSON/PDF/Office files were removed "
      "from the current public tree. Full original bytes and pre-cleanup Git "
      "history are retained in the encrypted archive, accessible only with "
      "the separately held RSA private key. The original Bicep teaching file "
      "and explanatory notes remain here.\n\n"
      "Public historical commits, PR references and distributed clones must "
      "still be considered when assessing exposure.\n",encoding="utf-8")
    print("AZURE_SANITIZATION_SUCCESS",json.dumps({
        "azure_files_preserved":len(originals),
        "raw_evidence_files":len(old),
        "deleted_from_active_public_tree":len(removed),
        "public_images":len(indexed),
        "markdown_links_retargeted":fixed,
        "ciphertext_sha256":sha256(blob),
        "ciphertext_bytes":len(blob)
    }))
if __name__ == "__main__":
    main()
