import type { Plugin as V1Plugin } from "@opencode-ai/plugin";
import type { Plugin } from "@opencode/plugin";
import type { Skill } from "@opencode/schema";
import { readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SERVER = "gainflow";
const MCP_URL = "https://mcp.gainflow.ai/mcp";
const skillsPath = join(dirname(fileURLToPath(import.meta.url)), "skills");

/** With no key OpenCode signs in through the browser. A key is for machines without one, such as CI. */
function remoteServer() {
  const key = process.env.GAINFLOW_API_KEY;
  return key
    ? { type: "remote" as const, url: MCP_URL, headers: { Authorization: `Bearer ${key}` }, oauth: false as const }
    : { type: "remote" as const, url: MCP_URL };
}

/** Reads the name, the one-line description and the body of a bundled SKILL.md. */
function readSkill(path: string) {
  const text = readFileSync(path, "utf8");
  const parts = text.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const field = (name: string) => parts?.[1].match(new RegExp(`^${name}: *(.+)$`, "m"))?.[1].trim();
  const name = field("name");
  const description = field("description");
  if (!parts || !name || !description) throw new Error(`${path}: a skill needs a name and a description`);
  return {
    path,
    name,
    description: description.startsWith('"') ? String(JSON.parse(description)) : description,
    content: parts[2].trim(),
  };
}

function bundledSkills() {
  return readdirSync(skillsPath, { withFileTypes: true })
    .filter((entry) => entry.isDirectory())
    .map((entry) => readSkill(join(skillsPath, entry.name, "SKILL.md")));
}

export default {
  id: "gainflow",
  // OpenCode 1 calls server(), OpenCode 2 calls setup(). A server named gainflow in the user's own config wins.
  async server() {
    return {
      async config(input) {
        const config = input as typeof input & { skills?: { paths?: string[] } };
        config.mcp ??= {};
        config.mcp[SERVER] ??= { ...remoteServer(), enabled: true };
        config.skills ??= {};
        config.skills.paths ??= [];
        if (!config.skills.paths.includes(skillsPath)) config.skills.paths.push(skillsPath);
      },
    };
  },
  async setup(ctx) {
    const skills = bundledSkills();
    await ctx.mcp.transform((editor) => {
      if (!editor.get(SERVER)) editor.set(SERVER, remoteServer());
    });
    await ctx.skill.transform((editor) => {
      for (const { path, name, description, content } of skills) {
        editor.add({
          id: name as Skill.ID,
          name: name as Skill.Name,
          description,
          path: path as Skill.Info["path"],
          content,
        });
      }
    });
  },
} satisfies Plugin.Plugin & { server: V1Plugin };
