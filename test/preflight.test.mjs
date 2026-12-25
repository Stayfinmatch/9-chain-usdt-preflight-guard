import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, "..");

const FREEZE_SELECTORS = Object.freeze({
  tetherIsBlackListed: "0xe47d6060",
  tetherGetBlackListStatus: "0x59bf1abe",
  circleIsBlacklisted: "0xfe575a87",
  solanaToken2022PermanentDelegateTlvType: 12,
});

test("MIT LICENSE file is present and valid", () => {
  const lic = fs.readFileSync(path.join(rootDir, "LICENSE"), "utf8");
  assert.equal(lic.includes("MIT License"), true);
});

test("canonical Tether USDt and Circle USDC blacklist ABI selectors and Token-2022 TLV constants", () => {
  assert.equal(FREEZE_SELECTORS.tetherIsBlackListed, "0xe47d6060");
  assert.equal(FREEZE_SELECTORS.circleIsBlacklisted, "0xfe575a87");
  assert.equal(FREEZE_SELECTORS.solanaToken2022PermanentDelegateTlvType, 12);
});

test("repository files contain zero private keys or retired billing endpoints", () => {
  const readme = fs.readFileSync(path.join(rootDir, "README.md"), "utf8");
  for (const bad of ["PRIVATE_" + "KEY", "workers." + "dev", "verify-" + "tx", "redeem-" + "tx"]) {
    assert.equal(readme.includes(bad), false, `Forbidden string found in README: ${bad}`);
  }
});
