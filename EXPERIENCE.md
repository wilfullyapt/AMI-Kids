# EXPERIENCE — AMI-Kids (screenless child device)

**SKU id:** `ami-kids`  
**Form:** Mic + speakers, **no screen** (badge/LED ok) · school / bag friendly  
**Role in family:** Child-present companion with **strict caps**; reaches **home keep** and **parent pocket** over remote link  
**Pairing:** Parent [mobile-ami](https://github.com/wilfullyapt/mobile-ami) enrolls device · home base [AMI-Stronghold](https://github.com/wilfullyapt/AMI-Stronghold) holds deep teacher/hearth SoR

## Human experience

A kid talks to a small always-listening-friendly device at school or on the go. It teaches and comforts within **parent policy**. It does **not** freestyle the open web. When school Wi‑Fi allows, it reaches **home** so family and parent pocket stay in the loop — not a random cloud babysitter.

## Headspaces (organs) — target enable set

| id | Default | Job on this device |
|----|---------|-------------------|
| **corespace** | ON (thin) | Time tools safe for kids; not adult admin door |
| **teacher** | ON | **Primary entry** — lessons, stories, quizzes; per-child state keyed by claim |
| **neighbors** | ON (client) | Reach parent pocket + home keep; no directory host |
| **keeper** | ON (thin) | Battery/link/“who am I paired to” explain — no forge promote |
| **markdown** | OFF / filtered | Optional shared list **read** later; no free note exfil |
| **hearth** | OFF | Coordination lives on keep/parent; kid may get read-only nudges later |
| **ward** | OFF | No local firewall brain; protection is home keep |
| **builder** | OFF | Never |
| **forge** | OFF | Never train/promote on device |
| **media** | OFF | Optional later stories-only plugin |
| **courier** | OFF here | Parent pocket owns capture courier |

### Entry

- Known child claim → **teacher** only (default)
- Unknown / guest → safe intro, no progress write, no family data
- Parent pin override (rare) → still teacher-capped tool allowlist

### Safety walls

- Caps from Vox template `limited-child` (or parent pin profile)
- Educational tools only; no unconstrained browser agent
- No hearth money tools, no builder, no ward mutate
- No cloud export of child utterances by default
- School network: outbound only to **paired home** endpoints (VPN/wire posture TBD in craft)

## Sync

| Direction | What |
|-----------|------|
| Keep → Kids | Promoted teacher skills, lesson pack, schedule windows, parent policy etag |
| Kids → Keep | Progress events, low-content receipts (structural), battery/link health |
| Parent mobile ↔ Kids | Pairing, “where is device”, emergency parent ping, policy push |
| Never | Raw continuous audio upload default, gallery biometrics on device as SoR, adult secrets |

## Crons (device)

- teacher gentle lesson nudge (parent-approved windows only)
- neighbors reachability when radio up
- keeper battery/thermal on wake
- **no** nightly forge, **no** ward feed ingest

## Models / compute (intent)

- On-device: tiny STT + small TTS; chat **1B-class or offload to keep** when linked  
- No vLLM, no GPU train  
- Hardware: low-power SBC or MCU+companion module; long battery; durable shell

## Next code (this repo)

See [docs/NEXT.md](docs/NEXT.md).
