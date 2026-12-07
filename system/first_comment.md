# Automatic first comment (David, Dec 7)
Every post gets ONE comment from the page's own account immediately after it publishes, aligned with that video.
Pattern copied from the 75x winner (katie_wellness_tips): echo the video's hook/punchline -> one product or topic fact ->
keyword CTA -> "Make sure you're following so we can reach you" -> 3-5 hashtags.
Guardrail G2: never "the one I use" / "I take" / "what we take" (AI characters don't use products). No prices, no
treats/cures/reverses/prevents. Product comments start with or include "#ad".

Platforms: Instagram (Windsor instagram create_comment on the new media_id) and Facebook (Buffer first comment:
metadata.facebook.firstComment). TikTok and YouTube connectors cannot comment: skipped.
Queue fields (written by the nightly production run): "first_comment" (Instagram text) and "first_comment_fb" (Facebook
text; on affiliate/product items it carries the affiliate link + "(affiliate link, #ad)"). If missing, the posting run
writes them from the caption using the templates below.

## Templates
HEALTH product (MSL, NAD+, keyword ENERGY):
  "<hook echo> 😂 After 50 the body makes less NAD+, a molecule every cell uses to turn food into energy (research is
  still early). Want the link to the NAD+ we feature? Comment ENERGY 👇 Make sure you're following so we can reach you.
  #ad #over50 #healthyaging #NAD #womenover50"
  FB adds: "Link (affiliate link, #ad): <NAD+ link> Talk to your doctor before starting a supplement."
HEALTH product (CEC, magnesium, Facebook only):
  "<hook echo> 🌙 Magnesium is a mineral your body uses in hundreds of processes, and many adults don't get enough from
  food. Here's the magnesium glycinate we feature (affiliate link, #ad): <magnesium link> Talk to your doctor before
  starting a supplement. Follow Calm Evening Club for a calm evening tip every day."
HEALTH education (MSL, CEC): "<hook echo> <one-line tip from the video> Which one are you trying tonight? Tell us 👇
  Make sure you're following so you catch tomorrow's tip. #over50 #<topic> #healthyaging"
BEAUTY product (GBL, Solae, keyword BROWS):
  "<hook echo> 🎁 Stamp, press, done: fuller-looking brows in seconds, no steady hand needed. Want the link? Comment
  BROWS 👇 Make sure you're following so we can send it! #ad #SparseBrows #EyebrowStamp #Over40Beauty"
  FB adds: "Link (affiliate link, #ad): <Solae stamp link>"
BEAUTY education (GBL): "<hook echo> Which tip surprised you most? 👇 Follow for more easy beauty hacks! #BrowTips #Over40Beauty"
Links: NAD+ https://www.amazon.com/dp/B0DM2N7RNF?maas=maas_adg_7D097DD9F8361541D384EC13648D8C5E_afap_abs&ref_=aa_maas&tag=maas
  Magnesium: see calm/README.md. Solae stamp: see glow/README.md.
