# MCP Proxy Approach (one-mcp)

## Overview

This experiment uses one-mcp, a smart MCP proxy server that reduces token overhead through progressive tool discovery instead of loading all tool descriptions upfront.

## Key Concept: Progressive Discovery

**Traditional MCP Problem:**
```
Agent connects → Load ALL tools from ALL servers → 40,000+ tokens before starting
```

**one-mcp Solution:**
```
Agent connects → Load 2 meta-tools → ~400 tokens
Agent needs tools → Call describe_tools → Load only needed tools → ~2,000 tokens
Total: ~2,400 tokens (94% reduction)
```

## How It Works

### 1. Initial Connection (Minimal Overhead)
When Claude Code connects to one-mcp, it sees only 2 meta-tools:
- `describe_tools` - Fetch tool descriptions on demand
- `use_tool` - Execute tools through proxy

**Token cost:** ~400 tokens (vs 10,000+ for direct MCP)

### 2. Progressive Discovery
When you need specific tools, call `describe_tools`:
```json
{
  "serverNames": ["data-analysis-optimized"]
}
```

This loads only the tools from that server into context.

**Token cost:** ~2,000 tokens (only for servers you actually use)

### 3. Tool Execution
Execute tools through the proxy using `use_tool`:
```json
{
  "serverName": "data-analysis-optimized",
  "toolName": "analyze_csv_file",
  "arguments": { ... }
}
```

## Configuration Files

### mcp-config.yaml
Defines the backend MCP servers:
```yaml
mcpServers:
  data-analysis-optimized:
    command: node
    args:
      - ../mcp-approach-optimized/server.js
    config:
      instruction: "Optimized data analysis tools"
```

### .mcp.json
Configures Claude Code to use the one-mcp proxy:
```json
{
  "mcpServers": {
    "one-mcp": {
      "command": "npx",
      "args": ["-y", "@agiflowai/one-mcp", "mcp-serve", "--config", "./mcp-config.yaml"]
    }
  }
}
```

## Expected Token Savings

### Single Server Scenario (This Experiment)
- **Without proxy:** ~10,000 tokens (all tools loaded upfront)
- **With proxy:** ~2,400 tokens (meta-tools + on-demand discovery)
- **Savings:** ~76% reduction in overhead

### Multi-Server Scenario (10 servers)
- **Without proxy:** ~100,000 tokens (all servers loaded)
- **With proxy:** ~2,400 tokens (only load what you use)
- **Savings:** ~97% reduction in overhead

## Comparison with Other Approaches

| Approach | Initial Overhead | Tool Loading | Execution |
|----------|------------------|--------------|-----------|
| Direct MCP | High (all tools) | Upfront | Direct |
| MCP Proxy | Low (2 tools) | On-demand | Via proxy |
| MCP Optimized | High (all tools) | Upfront | Direct |
| Code Approach | None | N/A | Generate code |

## When to Use MCP Proxy

✅ **Good for:**
- Projects with many MCP servers (5+)
- Large MCP servers with many tools (50+ tools)
- When initial context window is limited
- Team environments with shared MCP configurations
- Exploratory workflows (don't know which tools needed)

❌ **Less beneficial for:**
- Single small MCP server
- When you always use all available tools
- Simple, predictable workflows

## Architecture

```
Claude Code
    ↓
one-mcp Proxy (400 tokens)
    ├─ Meta-tool: describe_tools
    └─ Meta-tool: use_tool
         ↓
    [On-demand discovery]
         ↓
data-analysis-optimized MCP Server
    ├─ analyze_csv_file
    └─ create_visualization_from_file
```

## Benefits

1. **Massive token savings** - 90%+ reduction in initial overhead
2. **Faster startup** - Load tools only when needed
3. **Scalability** - Add 100+ servers without context bloat
4. **Centralized config** - Single YAML file for all servers
5. **Team sharing** - One config for entire team

## Trade-offs

**Pros:**
- Dramatically lower initial token cost
- Scales infinitely with number of servers
- Centralized management

**Cons:**
- Extra layer of indirection (proxy)
- Requires on-demand tool discovery step
- Slightly more API calls (describe + use)
- Proxy maintenance overhead

## CLI Usage

The one-mcp package also provides CLI commands:

```bash
# List all available tools
npx @agiflowai/one-mcp list-tools --config mcp-config.yaml

# Describe specific tools
npx @agiflowai/one-mcp describe-tools --config mcp-config.yaml --tools analyze_csv_file

# Execute a tool directly
npx @agiflowai/one-mcp use-tool --config mcp-config.yaml \
  --tool-name analyze_csv_file \
  --args '{"file_path": "data.csv", "analysis_type": "all"}'
```

## Resources

- [one-mcp GitHub](https://github.com/AgiFlow/aicode-toolkit/tree/main/packages/one-mcp)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [AgiFlow Documentation](https://agiflow.io)
