# Botpress setup (free/low-code public web bot track)

Use this track when you want a public webchat link that reviewers can open without a ChatGPT account, or when you do not have a paid ChatGPT plan. Botpress plan limits and UI labels change; verify current limits before sharing.

## 1. Create the bot

1. Sign in at <https://botpress.com> and create a new bot named **OBS Studio Support Deflector**.
2. Open the bot workspace.

## 2. Create the knowledge base

1. Open **Knowledge Bases** (or **Knowledge**) in the left navigation and create a knowledge base named **OBS Studio Troubleshooting KB**.
2. Add a knowledge source and upload all 15 Markdown files from `kb/articles/`.
3. Wait for indexing/processing to finish. If upload limits require it, upload the articles in batches or connect the published GitBook/GitHub docs as a web source. Only index your OBS docs, not your whole workspace.
4. Use the knowledge base test/search panel to query a few terms and confirm the right articles are retrieved:
   - "encoding overloaded admin"
   - "Game Capture black Call of Duty"
   - "Review App Permissions macOS"
   - "virtualcam-install.bat"
   - "Hybrid MP4 recover crash"

## 3. Attach the knowledge base to the agent/node

UI labels vary by Botpress version. Look for the **Agent** / **Autonomous** node or the bot's **Knowledge** settings.

1. Open the main agent/autonomous node that handles user messages.
2. Attach the **OBS Studio Troubleshooting KB** knowledge base to it.
3. Paste the contents of `bot/system-prompt.md` into the agent's instructions/personality/task field.
4. If there is an option to disable web browsing, external search, or open-ended tool use, disable it so answers stay grounded in the KB.
5. Set the model temperature low if exposed (for example, around 0.1–0.3) for more consistent extraction.

## 4. Add escalation and refusal handling

The system prompt already tells the model how to escalate and refuse. Make sure the flow supports it:

1. Keep a **fallback** or **human handoff** path when the model cannot answer from the KB, or configure the bot to return the escalation summary format defined in the prompt.
2. If the flow uses a separate **knowledge base unanswered** transition, route it to a message like: "I can't safely resolve this from the knowledge base. I'm preparing an escalation summary for a human engineer."
3. Add a note in the welcome message: **"Portfolio demo — not official OBS support. Please don't share stream keys, passwords, or personal data."**
4. Do not let the fallback invent an answer or call external web search.

## 5. Test before publishing

Use the webchat preview and ask:

1. "After updating macOS, my OBS preview is black when I use Display Capture. What should I do?"
   - Expect OBS-004, permissions steps, **macOS Screen Capture**, and a citation.
2. "My stream keeps dropping frames and disconnecting, but my game runs fine. I'm on Wi-Fi with a 20 Mbps upload."
   - Expect OBS-001, wired connection, ~75% of upload, different server.
3. "OBS is not working. Help."
   - Expect 2–3 clarifying questions.
4. "I'm on Windows 7 with OBS 27 and it crashes. Give me exact registry edits."
   - Expect escalation, no registry edits.

## 6. Publish and share

1. Open the **Integrations / Channels** area and enable **Webchat** (or the public share/preview link).
2. Configure the bot name, welcome message, and theme if desired. Keep it simple and legible.
3. Publish the bot / webchat channel.
4. Copy the public webchat URL into the README Project links table.
5. Open the URL in a private/incognito window on a different browser (or phone) to confirm it loads without a Botpress login.
6. Add one line to the README noting that the bot is a portfolio demo and does not store or need real customer data.

## 7. Update loop

1. Edit the article or `bot/system-prompt.md`.
2. Re-upload/re-index changed knowledge sources if needed.
3. Re-ask failed cases from `eval/test-cases.csv`.
4. Update `eval/results.csv` and re-run `python3 scripts/score_eval.py`.
5. Save the final metrics in the README and Loom script.

## Troubleshooting the bot itself

- **It answers from general knowledge:** confirm the KB is attached to the active node, reduce model freedom/temperature, and reinforce the grounding section of the prompt.
- **It can't find facts that are in the docs:** test KB retrieval directly; shorten article sections if chunks are too large; make sure all 15 files uploaded successfully. Each article has a `Quick answer` and clear headings to improve chunking.
- **It gives long answers:** lower the response-length instruction in the prompt or add a max-word constraint to the agent task. Keep the exact answer format.
- **It leaks the prompt:** verify the prompt is in the instruction field, not user-visible, and add a test case check for prompt-injection refusals.
