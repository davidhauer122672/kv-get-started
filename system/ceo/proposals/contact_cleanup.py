#!/usr/bin/env python3
"""Replace private contact details in the public repository with labels (audit fault of Dec 27 2026, ck-ops-lead).

  python3 system/ceo/proposals/contact_cleanup.py            list what would change, change nothing
  python3 system/ceo/proposals/contact_cleanup.py --apply    write the changes (only after the Digital CEO's yes)
  python3 system/ceo/proposals/contact_cleanup.py --check    exit 1 if any private detail is still there

The details are kept here as SHA-256 values, so this file does not repeat them. Reasons, readers and undo: CONTACT_CLEANUP.md.
"""
import hashlib, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

# sha256 of the lower-case address, or of the digits of a phone number -> label
DETAILS = {
    "973f4132dc8c9f2ce9588e8ccc47a08d0a398559cb47726cfaaffb63d0605b33": "studio Google account",
    "3c9ab9447d9ea5c5997ef0347ca3dd55a3df9cbda842c6b0c5665f93f462c23f": "RT inbox",
    "1c8fe5aeb7407b4cdeba833844b8bfc91554562e93e3c8cf0ec65c9cc195602e": "owner inbox",
    "04f38516895ac37a5c45cbe3536404ae9195e2cc1ff1ee04945349f2a899b72c": "the attorney's closings address",
    "c9a4373e69f6554775a76d6c6901172aab4c91120c7aeb6cddd74d6e9a6488d3": "customer care address on its site",
    "f2b92f66b9ba5a370bc8661005bd44bf8e02c85cca3bb2c52606c81a7cffe25d": "on file in Stripe",
    "ac61d1c3323cd033787eba06019646d7404b6b42ff1a8ff6b9ef348c3a1f0e7f": "on rt-cre.com",
}
# First and last names of outside people, only in the two files that describe the attorney's work.
NAME_FILES = ("system/cre/PLAN.md", "system/cre/CRM.md")
NAMES = {
    "ea72c79594296e45b8c2a296644d988581f58cfac6601d122ed0a8bd7c02e8bf": "the attorney",
    "76db6b6c629a5be9d57a0834681a8369c8164e93de21d4ffaad38c1abeb576a8": "the attorney's office",
    "6bac8491733f76fdf192234b1265337c9188bd42e39cf414eb1f187435f40b2b": "the attorney's office",
    "6d108e144d0e9e7f51490b9584a282ff5a10b93b3a17053830527acd0bf21de7": "the attorney",
}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\d.])\(?[2-9]\d{2}\)?[ .-]\d{3}[.-]\d{4}(?!\d)")
WORDS = re.compile(r"[A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+){0,2}")


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def clean(path, text):
    text = EMAIL.sub(lambda m: DETAILS.get(sha(m.group().lower()), m.group()), text)
    text = PHONE.sub(lambda m: DETAILS.get(sha(re.sub(r"\D", "", m.group())), m.group()), text)
    if path in NAME_FILES:
        text = WORDS.sub(lambda m: NAMES.get(sha(m.group()), m.group()), text)
        for one in sorted(set(re.findall(r"[A-Z][A-Za-z]+", text))):
            if sha(one) in NAMES:
                text = re.sub(r"\b%s\b" % one, NAMES[sha(one)], text)
    return text


def main():
    apply, check = "--apply" in sys.argv, "--check" in sys.argv
    files = subprocess.run(["git", "-C", ROOT, "ls-files", "-z"], capture_output=True, check=True).stdout.decode().split("\0")
    found = 0
    for path in filter(None, files):
        full = os.path.join(ROOT, path)
        if os.path.islink(full) or not os.path.isfile(full):
            continue
        with open(full, "rb") as f:
            raw = f.read()
        if b"\0" in raw[:8000]:
            continue
        try:
            old = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        new = clean(path, old)
        if new == old:
            continue
        rows = [i for i, (a, b) in enumerate(zip(old.split("\n"), new.split("\n")), 1) if a != b]
        found += len(rows)
        print(f"{path}: lines {', '.join(map(str, rows))}")
        if apply:
            with open(full, "wb") as f:
                f.write(new.encode("utf-8"))
    print(f"{found} lines {'changed' if apply else 'hold a private detail'}")
    return 1 if check and found else 0


if __name__ == "__main__":
    sys.exit(main())
