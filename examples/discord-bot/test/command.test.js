import test from "node:test";
import assert from "node:assert/strict";
import { respondToCommand } from "../command.js";

test("/hello returns a Discord message response", () => {
  assert.deepEqual(respondToCommand("hello", "Ada"), {
    type: 4,
    data: { content: "Hello, Ada!" },
  });
});

test("/hello uses a friendly fallback for a missing or blank name", () => {
  assert.equal(respondToCommand("hello").data.content, "Hello, there!");
  assert.equal(respondToCommand("hello", "   ").data.content, "Hello, there!");
});

test("unrecognized commands are left for the caller to handle", () => {
  assert.equal(respondToCommand("goodbye", "Ada"), null);
});
