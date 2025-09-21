// mcp_client.ts
import axios from "axios";

async function main() {
  // 1. Discover tools
  const tools = await axios.get("http://localhost:8000/tools");
  console.log("🔎 Discovered tools:", tools.data);

  // 2. Pick a tool dynamically (e.g., calculator)
  const calcResult = await axios.post("http://localhost:8000/invoke", {
    tool: "calculator",
    input: { expression: "12 * (5 + 3)" }
  });
  console.log("🧮 Calculator result:", calcResult.data);

  // 3. Call summarizer dynamically
  const sumResult = await axios.post("http://localhost:8000/invoke", {
    tool: "summarizer",
    input: { text: "MCP servers help agents. They standardize tool usage. This improves workflows." }
  });
  console.log("📝 Summary result:", sumResult.data);
}

main();
