# Encrypted original Azure source and Git history

This public folder holds strongly encrypted, authenticated ciphertext, not unredacted readable Azure evidence. The encrypted ZIP includes all original Azure lab files (including the 304 PNG images), original JSON/Office/PDF exports, and a complete pre-cleanup Git history bundle. Every original file is preserved with SHA256 in an encrypted inventory.

The RSA private decryption key was provided privately to the owner. NEVER commit it, the decrypted ZIP, or an unredacted source image to the public repo. Without the key the backup cannot be recovered.

To restore, install cryptography and use the tools/decrypt_azure_archive.py script with your private key. Old GitHub commit/PR URLs and external copies require separate remediation.
