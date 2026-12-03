# Command Center: data contract for `today/<date>` and `plans/<date>`

The Command Center page (https://claude.ai/artifact/PbmhDaYyJsdoRZUQQPKj1q, v39, the restored full page) renders at once and loads each live source in parallel with its own timeout; the "Morning brief" panel reads `today/<date>` and the plan reads `plans/<date>` from its db, so they work even when connectors are unavailable (e.g. on the phone).
It calls no connector until Ilan clicks a button. Everything it shows comes from the two documents below,
which the morning brief (and any agent that refreshes the brief) writes with `ArtifactData`.

- Doc id is the Israel date, `YYYY-MM-DD` (read the system clock, principle 5).
- Access rule: `{path: "", read: "view", write: "owner"}`. Only Ilan (and agents acting as him) can write.
- Write with `set` when the doc does not exist yet; afterwards `update` with `if_version` from your last read.
- The page re-renders live when a doc changes. Never overwrite `handled` (see below) when you refresh a doc:
  read it first and carry it over, or use `update` on the other fields only.
- The "רענן עכשיו" button fires scheduled task `trig_01Esk6zwQiY1f313Gci4ZPD9`, which must rebuild today's doc.

## `today/<YYYY-MM-DD>`

```jsonc
{
  "date": "2026-12-03",
  "generatedAt": "2026-12-03T10:15:00+02:00",   // ISO with offset, or "HH:MM"; shown as "עודכן HH:MM"
  "context": "…",                                // Hebrew, one line: the shape of the day

  "top3": [                                      // the 3 things that matter most today
    { "id": "t-…", "title": "HE", "why": "HE", "action": "HE: the next physical step",
      "link": "https://…", "itemRef": "monday item id (optional)" }
  ],

  "decisions": [                                 // Ilan's calls (budget, approval, commitment). Nothing is sent from here.
    { "id": "d-…", "title": "HE, start with a Hebrew word so RTL reads right",
      "recommendation": "HE, at most 10 words, no invented facts",
      "link": "https://…", "ledgerId": "Shared Memory row id (optional)" }
  ],

  "waiting": [                                   // people waiting on Ilan; the main section
    {
      "id": "w-…",
      "who": "Name (Org)",
      "channel": "slack" | "gmail",
      "external": true,                         // anyone outside monday.com in the conversation
      "isDecision": false,                      // true: no send button, only מאשר / לא (marks handled, sends nothing)
      "ask": "HE, one line: what they want",
      "since": "DD.MM",
      "link": "https://… (the thread)",
      "score": 0-100,                           // rows sort by score, high first
      "bucket": "must" | "should" | "later",    // "must" shows at most 3; extra musts flow into "should"; "later" is collapsed
      "suggestion": "reply text",               // see rules below; "" for a decision
      "target": {                               // copied from get_thread / slack_read_thread, never from search previews
        "slack": { "channel_id": "C…|D…|G…", "thread_ts": "1796….123456 (optional)" }
        // or
        "gmail": { "replyToMessageId": "Gmail message id of the latest message",
                   "to": ["addr"], "cc": ["addr"], "subject": "Re: …" }
      },
      "ledgerId": "Shared Memory row id (optional)"
    }
  ],

  "followups": [                                 // Ilan is waiting on them
    { "id": "f-…", "who": "Name", "what": "HE", "since": "DD.MM", "link": "https://…",
      "draftLink": "https://… (optional: an existing follow-up draft)" }
  ],

  "meetings": [                                  // today's meetings with other people, HH:MM local
    { "start": "11:30", "end": "12:00", "title": "as in Calendar", "prep": "HE (optional)" }
  ],

  "handled": {                                   // written by the PAGE only. Agents carry it over, never reset it.
    "<itemId>": { "action": "sent|slack_draft|gmail_draft|approved|declined|done", "at": "ISO" }
  }
}
```

### What the page does with a `waiting` row

| Row | "שלח" button | Tool |
|---|---|---|
| Slack, internal | sends, after an inline confirm "לשלוח ל-<who>?" | `Slack.slack_send_message` (`channel_id`, `thread_ts`) |
| Slack, external | saves a Slack draft only | `Slack.slack_send_message_draft` |
| Gmail, internal or external | saves a Gmail draft only, never sends | `Gmail.create_draft` with `replyToMessageId`, `to`, `cc`, `subject` |
| `isDecision: true` | no send; מאשר / לא only mark `handled` | none |

"הנחיה" rewrites the suggestion with Claude (`sample`) from a one-line Hebrew instruction, keeping the reply's language.
"סיימתי" marks the row handled. Every action writes `handled.<id>`; the row collapses to a ✓ line.

### Rules for the agent that fills `waiting[].suggestion`

- English, or the sender's language when the thread is Hebrew/Portuguese/Spanish. Opens with a short how-are-you (R-32).
- Never invent facts, dates, numbers or links. Put what only Ilan knows in `[Ilan: …]` placeholders.
- A budget, approval or commitment is never drafted as a reply (principle 8, R-19): set `isDecision: true` and `suggestion: ""`,
  or put it under `decisions`.
- External recipients: no internal considerations (R-33), never mention reserve duty.
- Never cc or tag Yuval Apeloig (R-33). In Hebrew write מאנדיי (R-36).
- `target` ids and addresses come from `get_thread` / `slack_read_thread`, never from search previews.
- A DM target is the person's user id (`U…`) or the DM channel the thread lives in, as read from the thread.

## `plans/<YYYY-MM-DD>` (the day's focus blocks)

```jsonc
{
  "date": "2026-12-03",
  "generatedAt": "ISO",
  "context": "HE (optional)",
  "calendarNote": "free gaps / notes (optional)",
  "blocks": [
    {
      "id": "b1",
      "title": "English only (R-27), without the 'Focus: ' prefix",
      "kind": "reply|decision|task|prep|…",
      "why": "HE", "whyEn": "EN (goes into the event description)",
      "links": [{ "label": "EN", "url": "https://…" }],
      "start": "HH:MM", "durationMin": 30, "priority": 1-3,
      "status": "proposed" | "booked" | "done" | "skipped",
      "eventId": "Google Calendar event id (when booked)",
      "eventLink": "Google Calendar htmlLink (when booked)"
    }
  ]
}
```

### Booked blocks (since 03.12, Ilan)

- The morning brief books the day's blocks itself: one `Focus: <title>` event each, busy, no guests, no notifications,
  only in real free time (R-26). It then writes the block with `status: "booked"`, `eventId` and `eventLink`.
- The page shows a booked block with ✓ and "פתח ביומן". Ilan can change its start or length and press "הזז ביומן":
  the page re-reads the calendar, refuses an event whose title does not start with `Focus:`, warns on overlap,
  calls `Google Calendar.update_event` (`eventId`, `startTime`, `endTime`, `notificationLevel: NONE`) and writes the new
  `start` / `durationMin` back to the block.
- Blocks left `proposed` are booked from the page with "סגור הכל ביומן": it reads the calendar first, skips any block that
  overlaps a meeting or has a non-English title, creates the event, and writes `status: "booked"` + `eventId`.
- `done` / `skipped` are set by the page (check-ins) or the brief; booked blocks are never deleted by the page.
