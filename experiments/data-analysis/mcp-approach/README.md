# MCP Approach - Data Analysis

This experiment uses a custom MCP (Model Context Protocol) server to provide data analysis and visualization tools to Claude.

## Setup

### 1. Install Dependencies

```bash
cd experiments/data-analysis/mcp-approach
npm install
```

### 2. Install Python Dependencies

The MCP server uses Python for creating visualizations:

```bash
pip3 install matplotlib seaborn numpy
```

### 3. Configure Claude Desktop

Add the MCP server to your Claude Desktop configuration file:

**macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

**Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Add this configuration:

```json
{
  "mcpServers": {
    "data-analysis": {
      "command": "node",
      "args": [
        "/absolute/path/to/experiments/data-analysis/mcp-approach/server.js"
      ]
    }
  }
}
```

Replace `/absolute/path/to/` with the actual path to your project.

### 4. Restart Claude Desktop

After adding the configuration, restart Claude Desktop to load the MCP server.

## MCP Server Tools

The server provides 3 tools:

### 1. read_csv_data
Reads and parses CSV files into JSON format.

### 2. analyze_data
Performs statistical analysis on data:
- Department statistics (averages)
- Correlations
- Distributions
- Top performers

### 3. create_visualization
Creates charts using matplotlib:
- Bar charts
- Scatter plots
- Pie charts
- Line charts

## Running the Experiment

1. Open Claude Desktop
2. Copy the content from `CLAUDE.md`
3. Paste it into Claude Desktop
4. Claude will use the MCP tools to:
   - Read the CSV data
   - Perform analysis
   - Create visualizations
   - Save results

## Outputs

All outputs are saved in the `output/` directory:
- `salary_by_dept.png`
- `performance_by_dept.png`
- `experience_vs_salary.png`
- `location_distribution.png`

## Testing the MCP Server

You can test the server independently:

```bash
node server.js
```

The server will run on stdio and wait for MCP protocol messages.

## Troubleshooting

- **Python not found:** Ensure Python 3 is installed and accessible via `python3` command
- **Module errors:** Install required Python packages: `pip3 install matplotlib seaborn numpy`
- **MCP server not loading:** Check the absolute path in `claude_desktop_config.json`
- **Permission errors:** Ensure the server.js file has execute permissions
