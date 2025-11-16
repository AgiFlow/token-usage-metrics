# MCP Approach (Optimized) - Data Analysis

This experiment uses an **optimized** MCP server that minimizes token usage by accepting file paths instead of full data arrays.

## Key Differences from Standard MCP Approach

### Standard MCP Approach
- `read_csv_data` returns full data array → sent to Claude
- Claude passes data array to `analyze_data` → high token usage
- Claude passes computed data to `create_visualization` → high token usage

### Optimized MCP Approach
- `analyze_csv_file` accepts file path → reads data server-side
- `create_visualization_from_file` accepts file path → reads data server-side
- Data never passes through Claude's context → **minimal token usage**

## Setup

### 1. Install Dependencies

```bash
cd experiments/data-analysis/mcp-approach-optimized
npm install
```

### 2. Install Python Dependencies

```bash
pip3 install pandas matplotlib seaborn numpy
```

### 3. Configure Claude Desktop

Add the MCP server to your Claude Desktop configuration file:

**macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

**Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Add this configuration (alongside the standard MCP server if you want to compare):

```json
{
  "mcpServers": {
    "data-analysis-optimized": {
      "command": "node",
      "args": [
        "/absolute/path/to/experiments/data-analysis/mcp-approach-optimized/server.js"
      ]
    }
  }
}
```

Replace `/absolute/path/to/` with the actual path to your project.

### 4. Restart Claude Desktop

After adding the configuration, restart Claude Desktop to load the MCP server.

## MCP Server Tools

The server provides 2 optimized tools:

### 1. analyze_csv_file
Analyzes CSV file server-side by accepting file path.
- Reads file on server (no data in Claude's context)
- Supports `analysis_type: "all"` to get all analyses in one call
- Returns only computed results (small JSON)

### 2. create_visualization_from_file
Creates charts directly from CSV file by accepting file path.
- Reads file on server
- Generates chart using Python/matplotlib
- Returns only success message and file path

## Running the Experiment

1. **Open Claude Desktop**

2. **Verify MCP Tools are Available**

   You should see:
   - `analyze_csv_file`
   - `create_visualization_from_file`

3. **Paste the Experiment Prompt**

   Copy the entire content from `CLAUDE.md` and paste it into Claude Desktop.

4. **Let Claude Execute**

   Claude will:
   - Call `analyze_csv_file` once with `analysis_type: "all"` (gets all stats in one call!)
   - Call `create_visualization_from_file` 4 times (one per chart)
   - All visualizations saved in `output/`

## Outputs

All outputs are saved in the `output/` directory:
- `salary_by_dept.png`
- `performance_by_dept.png`
- `experience_vs_salary.png`
- `location_distribution.png`

## Expected Token Savings

Compared to standard MCP approach:

**Standard MCP:**
- `read_csv_data` response: ~500-1000 tokens (full data array)
- Multiple `analyze_data` calls: ~500-1000 tokens each (data + results)
- `create_visualization` calls: ~500-1000 tokens each (data in request)
- **Total: High token usage from passing data multiple times**

**Optimized MCP:**
- `analyze_csv_file` request: ~50-100 tokens (just file path + params)
- `analyze_csv_file` response: ~200-300 tokens (just computed results)
- `create_visualization_from_file` requests: ~100-150 tokens each (file path + config)
- `create_visualization_from_file` responses: ~50-100 tokens each (success message)
- **Total: Minimal token usage - data never in Claude's context**

## Troubleshooting

- **Python not found:** Ensure Python 3 is installed and accessible via `python3` command
- **Module errors:** Install required Python packages: `pip3 install pandas matplotlib seaborn numpy`
- **MCP server not loading:** Check the absolute path in `claude_desktop_config.json`
- **File not found:** Ensure CSV file exists at `../shared/sample-data.csv`
