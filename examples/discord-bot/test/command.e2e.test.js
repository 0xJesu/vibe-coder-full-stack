import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const cliPath = fileURLToPath(new URL("../cli.js", import.meta.url));

test("local end-to-end command path returns the expected greeting", () => {
  const result = spawnSync(process.execPath, [cliPath, "hello", "Ada"], {
    encoding: "utf8",
    timeout: 2_000,
  });

  assert.equal(result.error, undefined);
  assert.equal(result.status, 0);
  assert.equal(result.stdout, "Hello, Ada!\n");
  assert.equal(result.stderr, "");
});

test("local end-to-end command path rejects an unsupported command clearly", () => {
  const result = spawnSync(process.execPath, [cliPath, "unknown"], {
    encoding: "utf8",
    timeout: 2_000,
  });

  assert.equal(result.error, undefined);
  assert.equal(result.status, 2);
  assert.equal(result.stdout, "");
  assert.match(result.stderr, /Unsupported command/);
});
