# Phone schedule page (D-096-PHONE-1)
- Artifact slug: `a726504a-bc6d-4cfb-bad3-cb77c1ff5f3b` (title "Today's posts", private to David)
- Build: `python3 system/phone/build_today.py YYYY-MM-DD /home/claude/phone/index.html` (mkdir -p /home/claude/phone first; publish_files refuses files under /tmp)
- Publish: get_artifact(slug) for the live version, then publish_files with files=[{as: index.html, path: /home/claude/phone/index.html}],
  slug and base_version. Data is embedded (artifact pages cannot fetch), so it must be republished to refresh.
- When: Brain morning plan (last step) and evening review (after posting).
