# Minimal Discord `/hello` command logic

This example is a pure function that creates a Discord interaction response. It uses Node.js built-ins only: no bot framework, network calls, live deployment, or credentials. The response is a normal channel message (`type: 4`); an unsupported command returns `null` for the caller to handle.

The tiny `cli.js` wrapper is a **local classroom simulation** of the command-to-response path. It is not a Discord endpoint or gateway client and must not be presented as a live integration.

## Run the tests

Use Node.js 20 or newer:

```sh
node --test
```

Or run `npm test`. There are no packages to install. `command.test.js` exercises the pure handler; `command.e2e.test.js` starts the local CLI as a subprocess and checks the user-visible output and an unsupported-command error. No test contacts Discord.

## Connect it to a real Discord app later

This example is **not** an HTTP endpoint and is not deployable as-is. When you build the real interaction endpoint, follow Discord's current [official quick start](https://docs.discord.com/developers/quick-start/getting-started) and its linked interaction documentation for endpoint setup, PING handling, and request security. In particular, verify every request's Discord signature using the raw request body and the application's public key **before** trusting or processing its interaction payload. Do not skip signature verification, even for a demo or local tunnel. The pure `respondToCommand` function can be called only after that verified boundary.

The endpoint quick start may discuss application credentials for a later real integration. Do not put a bot token or any other real credential in this example's source. No credentials are needed to run its tests.
