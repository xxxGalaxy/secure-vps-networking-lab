import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import test from "node:test";
import vm from "node:vm";

const directory = process.env.WEATHERKIT_BUNDLE_DIR ?? ".";
const hashes = {
    request: "da05af299dd2172e1c25a2bff349cdda268114ee7fc43340cc48da29c76ea033",
    response: "ce1db90d77c44fce972db0c2e319845fc1d6a276d41d772c0294882e59d7f999",
};
for (const [kind, hash] of Object.entries(hashes)) {
    const bytes = await readFile(join(directory, kind + ".bundle.js"));
    assert.equal(createHash("sha256").update(bytes).digest("hex"), hash);
    for (const level of ["OFF", "WARN"]) {
        test(kind + " with explicit " + level, {timeout: 3000}, async () => {
            const logs = [];
            const record = (...values) => logs.push(values.join(" "));
            const url = kind === "request"
                ? "https://weatherkit.apple.com/api/v1/airQualityScale/en-US/TestScale"
                : "https://weatherkit.apple.com/api/v2/weather/en-US/0.01234/0.05678";
            const request = {url, method: "GET", headers: {}};
            const response = {status: 204, headers: {}, body: ""};
            const result = await new Promise((resolve, reject) => {
                try {
                    vm.runInNewContext(bytes.toString(), {
                        URL, TextDecoder, TextEncoder, console: {log: record, warn: record, error: record},
                        $loon: {}, $script: {startTime: Date.now()}, $argument: {LogLevel: level},
                        $request: request, $response: kind === "response" ? response : undefined,
                        $persistentStore: {read: () => null}, $done: resolve,
                    }, {timeout: 1000});
                } catch (error) { reject(error); }
            });
            assert.ok(logs.some(line => line.includes("Version: 3.3.2")));
            assert.doesNotMatch(logs.join("\n"), /https:\/\/weatherkit\.apple\.com|TestScale|0\.01234|0\.05678|❌/);
            assert.equal(kind === "request" ? result.url : result.status, kind === "request" ? url : 204);
        });
    }
}
