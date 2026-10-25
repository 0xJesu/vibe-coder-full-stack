// Local-only classroom harness: not a Discord endpoint or gateway client.
import { respondToCommand } from "./command.js";

const [commandName, userName] = process.argv.slice(2);
const response = respondToCommand(commandName, userName);

if (response === null) {
  console.error("Unsupported command. Try: hello [name].");
  process.exitCode = 2;
} else {
  process.stdout.write(`${response.data.content}\n`);
}
