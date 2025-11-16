# UTCP Code-Mode Approach

## Overview

This experiment uses UTCP (Universal Tool Calling Protocol) code-mode, which enables Claude to write and execute TypeScript code that calls MCP tools within a single execution context.

## Key Advantages

**Compared to Traditional Tool Calling:**
- ✅ **88% fewer API round trips** - Write code once, execute multiple tools
- ✅ **68% fewer tokens** - Orchestration logic runs server-side
- ✅ **60% faster execution** - Parallel tool execution via Promise.all()
- ✅ **Full programming control** - Loops, conditions, data transformations
- ✅ **Type safety** - Full TypeScript support with auto-generated interfaces

## How It Works

Instead of Claude making separate API calls for each tool:

```
Traditional:
Claude → API Call 1 → Tool A → Response
Claude → API Call 2 → Tool B → Response
Claude → API Call 3 → Tool C → Response
(Sequential, 3 API calls)
```

UTCP code-mode executes code that orchestrates tools:

```
UTCP:
Claude → API Call 1 → Execute TypeScript:
                      ├─ Call Tool A
                      ├─ Call Tool B (parallel)
                      └─ Call Tool C (parallel)
                      → Combined Response
(Single API call, parallel execution)
```

## Experiment Setup

### Prerequisites

```bash
npm install @utcp/code-mode
```

### Configuration

The `.mcp.json` file configures the MCP server with optimized data analysis tools:

```json
{
  "mcpServers": {
    "data-analysis-utcp": {
      "command": "node",
      "args": ["../mcp-approach-optimized/server.js"]
    }
  }
}
```

### Running the Experiment

1. Start Claude Code in this directory
2. Paste the prompt from `CLAUDE.md`
3. Claude will write TypeScript code using UTCP
4. The code executes in a single API call

## Expected Results

### API Calls
- **Traditional MCP:** 5+ API calls (1 analysis + 4 visualizations)
- **UTCP Code-Mode:** 1-2 API calls (code execution with parallel tools)

### Token Usage
- Significantly lower than traditional tool calling
- Code orchestration doesn't bloat context
- Similar to MCP optimized approach

### Output Files
- `output/salary_by_dept.png`
- `output/performance_by_dept.png`
- `output/experience_vs_salary.png`
- `output/location_distribution.png`

## Comparison with Other Approaches

| Approach | API Calls | Token Usage | Flexibility | Parallelization |
|----------|-----------|-------------|-------------|-----------------|
| Code Approach | 11 | 219K | ⭐⭐⭐⭐⭐ | ❌ Sequential |
| MCP Vanilla | 6 | 106K | ⭐⭐ | ❌ Sequential |
| MCP Optimized | 3 | 41K | ⭐ | ✅ Manual |
| **UTCP Code-Mode** | **1-2** | **~35K** | ⭐⭐⭐⭐ | ✅ Programmatic |

## Key Benefits

1. **Best of Both Worlds:**
   - Flexibility of code approach
   - Efficiency of optimized MCP tools
   - Programmatic parallelization

2. **Reduced API Calls:**
   - Multiple tool calls in single execution
   - Parallel execution with Promise.all()
   - No back-and-forth for orchestration

3. **Developer Experience:**
   - Write familiar TypeScript code
   - Full IDE support and type checking
   - Easy debugging with console output

4. **Cost Efficiency:**
   - Fewer API calls = lower costs
   - Reduced token usage
   - Faster execution time

## Use Cases

Perfect for:
- ✅ Complex workflows with multiple tool calls
- ✅ Data processing pipelines
- ✅ Parallel operations (multiple independent tools)
- ✅ When you need both flexibility and efficiency
- ✅ Repeatable workflows with some customization

Less ideal for:
- ❌ Simple single-tool operations
- ❌ Highly exploratory tasks (pure code approach is simpler)
- ❌ When MCP tools aren't available

## Architecture

```
Claude Code
    ↓
UTCP Code-Mode Client
    ↓
TypeScript Code Execution (Sandbox)
    ├─→ MCP Tool: analyze_csv_file
    └─→ Promise.all([
          MCP Tool: create_visualization (chart 1),
          MCP Tool: create_visualization (chart 2),
          MCP Tool: create_visualization (chart 3),
          MCP Tool: create_visualization (chart 4)
        ])
    ↓
Combined Results → Back to Claude
```

## Resources

- [UTCP Code-Mode GitHub](https://github.com/universal-tool-calling-protocol/code-mode)
- [UTCP Documentation](https://utcp.dev)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
