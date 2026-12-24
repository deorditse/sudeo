import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const publicSettings = ["VITE_LEAD_ENDPOINT", "VITE_LEAD_ENABLED", "VITE_PRIVACY_APPROVED"] as const;
const guard = "github.event_name != 'pull_request' && github.ref == 'refs/heads/main'";

const step = (workflow: string, name: string) => {
    const body = workflow.split(`      - name: ${name}\n`)[1];
    assert.ok(body, `Missing workflow step: ${name}`);
    return body.split(/\n {6}- /)[0];
};

test("release builds carry only public lead configuration while PR builds stay disabled", () => {
    const dockerfile = readFileSync(new URL("../../Dockerfile", import.meta.url), "utf8");
    const instructions = dockerfile.replace(/\\\r?\n\s*/g, " ").split(/\r?\n/);
    const args = instructions.filter((line) => line.startsWith("ARG "));
    assert.deepEqual(args, [
        'ARG VITE_LEAD_ENDPOINT=""',
        "ARG VITE_LEAD_ENABLED=false",
        "ARG VITE_PRIVACY_APPROVED=false",
        "ARG SOURCE_REVISION",
    ]);
    const publicEnv = instructions.find((line) => line.startsWith("ENV VITE_LEAD_ENDPOINT="));
    assert.ok(publicEnv, "Public build arguments must reach Vite, not only be declared");
    for (const key of publicSettings) assert.ok(publicEnv.includes(`${key}=$${key}`), key);
    assert.doesNotMatch(dockerfile, /\bSUDEO_SMTP_|\bVITE_\w*(?:PASSWORD|TOKEN|SECRET)/);

    const workflow = readFileSync(new URL("../../../.github/workflows/deploy.yml", import.meta.url), "utf8");
    const pagesBuild = step(workflow, "Build and verify static site");
    const stack = workflow.split("  verify-test-stack:\n")[1]?.split("    steps:\n")[0];
    assert.ok(stack);
    for (const key of publicSettings) {
        const fallback = key === "VITE_LEAD_ENDPOINT" ? "" : "false";
        const mapping = key + ": ${{ " + guard + " && vars." + key + " || '" + fallback + "' }}";
        assert.ok(pagesBuild.includes(mapping), `Pages build missing gated ${key}`);
        assert.ok(stack.includes(mapping), `Container build missing gated ${key}`);
        assert.ok(step(workflow, "Build three separate exact-revision application images").includes(`--build-arg ${key}="$${key}"`), `Docker input missing ${key}`);
    }
    assert.doesNotMatch(step(workflow, "Test approved behavior contracts"), /VITE_LEAD|VITE_PRIVACY/);
    assert.doesNotMatch(pagesBuild + stack, /secrets\./, "Public settings must not be sourced from secret payloads");
});
