---
name: discord-bot-builder
description: Build or change a Discord app or bot using current official platform guidance, least privilege, secure interaction handling, and isolated testing. Use for slash commands, components, bot events, installation, or Discord integration work.
---

# Discord Bot Builder

1. **Inspect.** Read repository instructions and the [official Discord quick start](https://docs.discord.com/developers/quick-start/getting-started). Verify current docs and library versions before selecting APIs or intents.
2. **Specify behavior.** Define commands, users, responses, permissions, failures, and criteria. Request only required scopes, intents, and bot permissions.
3. **Protect credentials and requests.** Load app ID, public key, and token from environment/approved storage only. For HTTP interactions, verify signatures on raw bodies and reject invalid requests.
4. **Implement narrowly.** Validate options and authorize sensitive actions server-side. Respect rate limits; avoid unnecessary privileged intents.
5. **Test safely.** Test normal and adverse cases on a dedicated test server with synthetic data; never experiment with production tokens.
6. **Review incidents.** Have an agent probe signatures, permissions, replay, and leaks. Revoke/reset exposed tokens in Discord and remove copies.

## Verification

Verify current docs, minimum permissions, secret handling, signatures, tests, and diff. Disclose risks; require approval before release.
