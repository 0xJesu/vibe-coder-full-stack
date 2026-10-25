// Pure command logic: no network calls, Discord SDK, or credentials.
export function respondToCommand(commandName, userName = "there") {
  if (commandName !== "hello") {
    return null;
  }

  const name = typeof userName === "string" && userName.trim() !== ""
    ? userName.trim()
    : "there";

  // Discord Interaction Response Type 4 means CHANNEL_MESSAGE_WITH_SOURCE.
  return {
    type: 4,
    data: {
      content: `Hello, ${name}!`,
    },
  };
}
