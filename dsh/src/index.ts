/** Connects the hosted Gainflow MCP server to DeepSeek Harness and adds the Gainflow skills. */
import type { Context } from "@deepseek-ai/cordis";
import type {} from "@deepseek-ai/dsh-mcp-account";
import type {} from "@deepseek-ai/dsh-mcp-manager";
import type {} from "@deepseek-ai/dsh-skill";
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { ACCOUNT_COPY } from "./copy.js";

const PACKAGE = "dsh-plugin-gainflow";
const SERVER = "gainflow";
const MCP_URL = "https://mcp.gainflow.ai/mcp";
const KEY_NAME = "GAINFLOW_API_KEY";
const skillsPath = fileURLToPath(new URL("../skills/", import.meta.url));

export const name = "gainflow";
export const inject = ["mcpManager", "skills"];

/** Reads the name, the one-line description and the body of a bundled SKILL.md. */
function readSkill(directory: string) {
  const path = join(directory, "SKILL.md");
  const parts = readFileSync(path, "utf8").match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const field = (key: string) => parts?.[1]?.match(new RegExp(`^${key}: *(.+)$`, "m"))?.[1]?.trim();
  const skillName = field("name");
  const description = field("description");
  if (!parts?.[2] || !skillName || !description) throw new Error(`${path}: a skill needs a name and a description`);
  return {
    name: skillName,
    description: description.startsWith('"') ? String(JSON.parse(description)) : description,
    content: parts[2].trim(),
    path,
    source: "bundled",
    provider: PACKAGE,
  };
}

/** Registers the server and, where people sign in through the browser, its card on the Plugins page. */
function connect(ctx: Context): void {
  // An API key is for machines without a browser. DSH fills in the template itself and keeps the value out of its logs.
  const hasKey = Boolean(process.env[KEY_NAME]);
  ctx.mcpManager.register(SERVER, {
    transport: "streamable-http",
    url: MCP_URL,
    toolLoading: "on-demand",
    ...(hasKey
      ? { headers: { Authorization: `Bearer \${credential:${KEY_NAME}}` } }
      : { oauth: { credentialKey: `mcp-client/${SERVER}` } }),
  });

  // The sign-in card on the Plugins page. Profiles without that page, and sign-in by key, do without it.
  if (hasKey) return;
  ctx.inject(["mcpAccounts"], (scope) => {
    scope.effect(
      () => scope.mcpAccounts.register({ server: SERVER, packageName: PACKAGE, copy: ACCOUNT_COPY }),
      "gainflow: Plugins page account",
    );
  });
}

export function apply(ctx: Context): void {
  for (const entry of readdirSync(skillsPath, { withFileTypes: true })) {
    if (entry.isDirectory()) ctx.skills.register(readSkill(join(skillsPath, entry.name)));
  }
  // A server the person already named gainflow stays as they set it up.
  if (!ctx.mcpManager.list().some((server) => server.name === SERVER)) connect(ctx);
}
