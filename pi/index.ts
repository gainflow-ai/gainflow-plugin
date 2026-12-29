import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

const SERVER = "gainflow";
const MCP_URL = "https://mcp.gainflow.ai/mcp";

/** Adds the hosted Gainflow MCP server. The skills load from the package manifest. */
export default function gainflow(pi: ExtensionAPI) {
  pi.registerMcpServer(SERVER, {
    url: MCP_URL,
    description:
      "Read web pages, PDFs and YouTube video transcripts as Markdown or JSON, watch pages for changes, get brand kits and DESIGN.md files, search, map and crawl",
    // With no key Pi signs in through the browser. A key is for machines without one, such as CI.
    ...(process.env.GAINFLOW_API_KEY ? { headers: { Authorization: "Bearer ${GAINFLOW_API_KEY}" } } : {}),
  });
}
