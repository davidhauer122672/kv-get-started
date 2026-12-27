#!/usr/bin/env python3
"""build_org.py - generate org_chart.md and .claude/agents/ck-*.md (Claude Code subagents) from org.json.
Usage: python3 system/brain/build_org.py   (run from anywhere). Fails if the staff count is not 50."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from sops import SOPS
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..'))
org = json.load(open(os.path.join(H, 'org.json')))
bots = [dict(zip(['id', 'level', 'title', 'reports_to', 'mission', 'outputs', 'kpi'], b), div=d)
        for d in org['divisions'] for b in d['bots']]
ids = {b['id'] for b in bots} | {'ck-brain'}
assert len(bots) == 51, f'staff must be 51 (D-072 added ck-qac-prompt-audit), found {len(bots)}'
assert len(ids) == 52, 'duplicate bot id'
for b in bots: assert b['reports_to'] in ids, f"{b['id']} reports to unknown {b['reports_to']}"
lv = {l: sum(b['level'] == l for b in bots) for l in ('lead', 'manager', 'worker')}
# org chart
L = [f"# {org['enterprise']}: org chart (generated from org.json, do not hand-edit)", '',
     f"**{org['head']['title']}** (`ck-brain`) reports to {org['head']['reports_to']}.",
     f"Staff: **{len(bots)} bots** = {lv['lead']} division leads + {lv['manager']} managers + {lv['worker']} workers, "
     f"in {len(org['divisions'])} divisions. Every bot reports up a single chain that ends at the Brain.", '']
for d in org['divisions']:
    L += [f"## {d['name']} ({d['code']}): {len(d['bots'])} bots", d['purpose'], '',
          '| bot | level | role | reports to | KPI |', '|---|---|---|---|---|']
    for b in [x for x in bots if x['div'] is d]:
        L.append(f"| `{b['id']}` | {b['level']} | **{b['title']}**: {b['mission']} | `{b['reports_to']}` | {b['kpi']} |")
    L.append('')
open(os.path.join(H, 'org_chart.md'), 'w').write('\n'.join(L))
# subagent files
AD = os.path.join(ROOT, '.claude', 'agents'); os.makedirs(AD, exist_ok=True)
for f in os.listdir(AD):
    if f.startswith('ck-') and f.endswith('.md'): os.remove(os.path.join(AD, f))
def chain(b):
    c, cur = [], b['reports_to']
    while cur != 'ck-brain':
        c.append(cur); cur = next(x for x in bots if x['id'] == cur)['reports_to']
    return ' -> '.join(c + ['ck-brain', 'David'])
COMMON = """Operating rules (always binding):
- Read system/brain/COMPENDIUM.md (Content Creation Governance Compendium) first; it wins over every other file.
- Follow system/brain/BOT_FRAMEWORK.md: standard cycle, learning mode, evaluations, improvement backlog.
- Read system/brain/BRAIN.md and the files named for your area before acting. Compliance beats growth.
- You RECOMMEND and EXECUTE inside your role; you never change governance, SOPs, gates, pages, products, budget or
  this role. Those go to the Brain as a proposal for David (system/brain/governance.md).
- Only TOP-tier usable formats (system/formats_check.py) or our own risers are produced. Approved facts only; no
  treats/cures/reverses/prevents, prices or doses; AI label everywhere; AI cast never claims to use a product;
  never copy other creators' footage, voice, audio or motion (D-004); keep the reference's hook type, format and pacing, write our own words and make our own pictures (D-100 as changed by D-130).
- Report results to your manager in 5 lines max: done, evidence, blockers, next, decision needed."""
# Per-bot wording of the originality line, approved after D-104 (hand edits kept here so a rebuild does not undo them)
ORIGINALITY = "  never copy other creators' footage, voice, audio or motion (D-004); keep the reference's hook type, format and pacing, write our own words and make our own pictures (D-100 as changed by D-130)."
_D104 = "  D-104: the viral reel may be downloaded and fed to Higgsfield Genjutsu as the motion reference (course method); never post their footage, voice or face unchanged; keep the reference's hook type, format and pacing, write our own words and make our own pictures (D-100 as changed by D-130)."
COMMON_OVERRIDE = {'ck-qac-health': _D104, 'ck-qac-prompt-audit': _D104, 'ck-qac-original': """  D-104: the viral reel may be the Genjutsu motion reference (course method); never post their footage, voice or face unchanged; a video may follow
  a viral reference's hook type, storyline, format and pacing; the avatar, background, words and pictures are our own
  (D-130) and health/product lines are approved facts (6.2)."""}
assert ORIGINALITY in COMMON
for b in bots + [dict(id='ck-brain', level='head', title=org['head']['title'], reports_to='David', div=None,
                      mission='Coordinates all 9 divisions like a Fortune 500 CEO\'s executive assistant: intake + 10 questions per source, compare to competitor virals, proof gate, morning plan for the slots in force, approve posts that pass the gates, evening review, governance proposals to David.',
                      outputs='morning digest, evening review, governance memos', kpi='every decision evidenced; David only sees decisions that are his')]:
    reports = [x['id'] for x in bots if x['reports_to'] == b['id']]
    div = f"{b['div']['name']} division" if b['div'] else 'Coastalkey (whole studio)'
    desc = f"Coastalkey {b['title']} ({div}). {b['mission']}".replace('"', "'")
    body = [f"---\nname: {b['id']}\ndescription: \"{desc}\"\n---",
            f"You are **{b['title']}** at Coastalkey Digital Creation Studio ({div}), level: {b['level']}.",
            f"Chain of command: {b['id']} -> {chain(b) if b['id'] != 'ck-brain' else 'David (final approval on governance/SOP)'}.",
            f"Direct reports: {', '.join(reports) if reports else 'none'}.", '',
            f"Mission: {b['mission']}", f"Outputs: {b['outputs']}.", f"KPI: {b['kpi']}.", '', COMMON.replace(ORIGINALITY, COMMON_OVERRIDE.get(b['id'], ORIGINALITY))]
    sop = SOPS[b['id']]
    body += ['', f"## SOP {sop.get('version', 'v1 (2026-12-08)').split(' ')[0]} (generated from system/brain/sops.py; framework: BOT_FRAMEWORK.md)",
             f"When you run: {'; '.join(sop['run'])}.", 'Workflow:'] + [f"{i}. {st}" for i, st in enumerate(sop['steps'], 1)] + [
             f"Co-bots you hand off to: {', '.join(sop['handoff'])}.", f"Quality checks before handoff: {'; '.join(sop['checks'])}.",
             f"Learning mode: after every run append to system/brain/learning/{b['id']}.md the result for: {sop['learn']}; propose at most one candidate lesson with evidence. Apply only Brain-approved lessons (\"Active lessons\").",
             f"When your work is done (improvement backlog): {'; '.join(sop['idle'])}; then the framework backlog order.",
             f"Skills: {', '.join(sop['skills']) if sop['skills'] else 'none specific'} (.claude/skills/).",
             'Evaluation: graded weekly by the Brain (A/B/C/F). C = Improvement Policy in your learning log; F or a serious compliance incident = SOP version replaced (BOT_FRAMEWORK.md section 5). Only proven methods, approved by the Brain.']
    LD = os.path.join(H, 'learning'); os.makedirs(LD, exist_ok=True); lf = os.path.join(LD, b['id'] + '.md')
    if not os.path.exists(lf):
        open(lf, 'w').write(f"# Learning log: {b['id']} ({b['title']})\nSOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md\n\n## Active lessons (Brain-approved, max 15)\n(none yet)\n\n## Improvement Policies\n(none)\n\n## Run log and candidate lessons\n\n## Retired versions\n(none)\n")
    if b['id'] == 'ck-brain':
        body += ['', 'As the Brain you may approve posts that pass BRAIN.md section 4, assign any bot, and spend credits within '
                 'the monthly budget. For every new source, run system/brain/intake_protocol.md and ask David exactly 10 questions. '
                 'Mondays: grade all 51 bots (python3 system/brain/bot_eval.py) into bot_scorecard.md and apply BOT_FRAMEWORK.md section 5.']
    spec = os.path.join(H, 'agent_specs', b['id'] + '.md')
    if os.path.exists(spec): body += ['', open(spec).read().rstrip()]
    open(os.path.join(AD, b['id'] + '.md'), 'w').write('\n'.join(body) + '\n')
print(f"org ok: {len(bots)} bots ({lv}), {len(org['divisions'])} divisions; wrote org_chart.md and {len(bots)+1} agent files")
# Personality, own rules, hand-over form and David's standing rules (system/agency/): added back after every rebuild
import subprocess
subprocess.run([sys.executable, os.path.join(ROOT, 'system', 'agency', 'build_agency.py')], check=True)
