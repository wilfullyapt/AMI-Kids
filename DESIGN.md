# DESIGN — AMI-Kids

**Status:** Phase 0 accepted skeleton  
**Visibility:** Public MIT  
**Hub Hermes profile:** none

## Thesis

AMI-Kids is a **screenless, child-capped** AMI endpoint. Parent **mobile-ami** pairs it; **AMI-Stronghold** holds authoritative teacher/hearth state. School Wi‑Fi is a path **home**, not a path to arbitrary internet agents.

## Noun splits

| Noun | Meaning |
|------|---------|
| AMI-Kids | This product |
| Parent pair | mobile-ami enrollment + policy push |
| Home keep | AMI-Stronghold (or glass-only home until keep ships) |
| teacher | Primary organ / entry |
| Vox claim | Child identity + caps |

## Topology (target)

```text
[Kid device] --school wifi / VPN--> [Home keep]
      ^                                  |
      |         pair + policy            |
      +-------- [Parent mobile-ami] <----+
```

## Safety

- Default tool allowlist educational only  
- Unknown voice → guest, no progress write  
- No builder, ward-admin, forge, money tools  
- No default cloud export of child audio/text  
- Parent can revoke pair remotely (craft later)

## Phase table

| Phase | Ship |
|-------|------|
| 0 | Package, EXPERIENCE, CI, DESIGN |
| 1 | Pairing protocol draft + claim consumer stub |
| 2 | Voice loop headless (wake → STT → teacher tools → TTS) |
| 3 | Remote tunnel to keep (auth device cert) |
| 4 | Hardware BOM + enclosure |
| 5 | School network soak + parent controls UI on mobile |
