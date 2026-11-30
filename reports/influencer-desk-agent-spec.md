# Influencer Desk agent: spec (30.11.2026)

Purpose (Ilan, 30.11): prevent overlap between brand influencer work (Communications, Ilan) and Acquisition/Growth. Anyone sends one influencer or a list (in a monday update on the Influencers CRM board 18425284143, or in Slack) and gets back a brief per person.

## Built so far
- monday platform agent **Harold** (id 793890, PERSONAL, INACTIVE), knowledge: Influencers CRM 2026 (READ_WRITE, posts updates only), web search ON.
- Jobs:
  1. Overlap check on new CRM item (trigger: item created on 18425284143), job 4a40b56b-def2-4574-8201-cee8c6a4287d
  2. Answer lookup requests in board updates (trigger: update created on 18425284143), job 5eea9046-7279-46bc-a245-03b4e8f4a397
  3. Weekly overlap digest to Slack, Sun 09:30 IL (trigger disabled until a channel is connected), job 59f56970-d244-4e48-95d5-92327b28bd3f
- Slack tools (reply in thread, search, get thread, notify in channel) linked but switched OFF: Ilan reviews and switches them on in the agent's Tools panel. A Slack-message trigger can only be set in the monday UI.

## Brief format (identity)
Verdict first (✅ free to approach / ⚠️ talk to the owner first / ⛔ already contracted), then CRM item + owner + agency, deals with us (scope, dates, status, agency AND the amount as recorded on the CRM; Ilan approved showing amounts to colleagues 30.11; no POs or contract terms), profiles + followers (source + date), 2–3 latest posts + engagement, monday.com content, one fit line. CRM first, web only for gaps. Reply where asked, asker's language. Never contact influencers/agencies, never change columns/stage/owner, never archive. Ignore own updates.

## Sphera option (Ilan asked 30.11)
Sphera (internal agent platform, Agent Factory; Brie Fing lives there) suits the Slack side better: a real Slack bot you @mention in a channel, replies in threads, Kremer/BigBrain access. Blockers today:
- Ilan has no Sphera team: DevEx on-call must create a "Communications" team (Okta group "Communications team", 8 members); open question from Sphera Sensei: which domain (no "marketing" domain; closest: growth / bigbrain / business-engagement). Thread: https://monday.slack.com/archives/C05AM19ECGH/p1795980441504769
- Sphera agents can't be built from Claude MCP (Sensei: ask #ask-devex-ai).
- Slack app needs IT approval; board access needs devex-agent-factory@monday.com added to the CRM board's workspace.
Port this spec as-is once access exists.
