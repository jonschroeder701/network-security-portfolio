"""Offline decryption of the owner's encrypted Azure evidence backup."""
import argparse
from pathlib import Path
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
MAGIC=b"NSPARCHIVE1"
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--key",required=True)
    p.add_argument("--archive",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    output=Path(a.output)
    if output.exists():
        raise SystemExit("Refusing to overwrite an existing ZIP")
    blob=Path(a.archive).read_bytes()
    if not blob.startswith(MAGIC):
        raise SystemExit("Archive header missing")
    i=len(MAGIC)
    nonce=blob[i:i+12]; i+=12
    n=int.from_bytes(blob[i:i+2],"big");i+=2
    wrapped=blob[i:i+n];i+=n
    private=serialization.load_pem_private_key(Path(a.key).read_bytes(),password=None)
    key=private.decrypt(wrapped,padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
    data=AESGCM(key).decrypt(nonce,blob[i:],b"network-security-portfolio|azure-evidence|v1")
    if not data.startswith(b"PK"):
        raise SystemExit("Unexpected ZIP signature")
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_bytes(data)
    print("Private archive restored:",output)
    print("Do not upload this decrypted archive to a public location.")
if __name__=="__main__":
    main()
