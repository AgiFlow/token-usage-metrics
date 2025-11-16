# Data Analysis Experiment - Execution Guide

This guide explains how to run both experiments to measure and compare token usage between MCP-driven and code-driven approaches.

## Prerequisites

### System Requirements
- Node.js 14+ installed
- Python 3 with pip
- Claude Desktop or Claude Code CLI

### Python Dependencies
```bash
pip3 install pandas matplotlib seaborn numpy
```

### Node Dependencies
```bash
cd /Users/vuongngo/workspace/tool-metrics
npm install
```

## Experiment Setup

### Common Setup (Both Experiments)

The experiments share the same data source:
- **CSV Data:** `shared/sample-data.csv` (20 employee records)
- **Expected Outputs:** 4 PNG visualizations

---

## Experiment 1: MCP Approach

**Goal:** Use MCP tools exclusively for data retrieval, analysis, and visualization.

### Setup Steps

1. **Install MCP Server Dependencies**
   ```bash
   cd experiments/data-analysis/mcp-approach
   npm install
   ```

2. **Configure Claude Desktop**

   Edit your Claude Desktop config file:
   - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

   Add this configuration:
   ```json
   {
     "mcpServers": {
       "data-analysis": {
         "command": "node",
         "args": [
           "/Users/vuongngo/workspace/tool-metrics/experiments/data-analysis/mcp-approach/server.js"
         ]
       }
     }
   }
   ```

   **Important:** Use the absolute path to your `server.js` file.

3. **Restart Claude Desktop**

   Completely quit and restart Claude Desktop to load the MCP server.

### Execution Steps

1. **Open Claude Desktop**

2. **Verify MCP Tools are Available**

   You should see the MCP tools available in the tool picker or when Claude suggests tools:
   - `read_csv_data`
   - `analyze_data`
   - `create_visualization`

3. **Paste the Experiment Prompt**

   Copy the entire content from `mcp-approach/CLAUDE.md` and paste it into Claude Desktop.

4. **Let Claude Execute**

   Claude will:
   - Use `read_csv_data` to load the CSV
   - Use `analyze_data` multiple times to compute statistics
   - Use `create_visualization` 4 times to create charts
   - All visualizations will be saved in `mcp-approach/output/`

5. **Monitor Output**

   Check `mcp-approach/output/` for generated files:
   - `salary_by_dept.png`
   - `performance_by_dept.png`
   - `experience_vs_salary.png`
   - `location_distribution.png`

### Token Measurement

To measure tokens in Claude Desktop:
- Enable the developer tools/console
- Look for API call logs showing input/output tokens
- Or use the Claude Desktop API inspector if available

---

## Experiment 2: Code Approach (Script-Driven)

**Goal:** Write and execute Python scripts to perform analysis and visualization.

### Setup Steps

1. **Navigate to Code Approach Directory**
   ```bash
   cd experiments/data-analysis/code-approach
   ```

2. **Verify Skills are Present**
   ```bash
   ls -la .claude/skills/
   ```

   You should see:
   - `analyze-csv/SKILL.md`
   - `visualize-data/SKILL.md`

### Execution Steps

#### Option A: Using Claude Desktop

1. **Open Claude Desktop**

2. **Set Working Directory**

   In Claude Desktop, navigate to or set the working directory to:
   ```
   /Users/vuongngo/workspace/tool-metrics/experiments/data-analysis/code-approach
   ```

3. **Paste the Experiment Prompt**

   Copy the entire content from `code-approach/CLAUDE.md` and paste it into Claude Desktop.

4. **Skills Will Auto-Activate** (if project skills are supported)

   The skills in `.claude/skills/` should be available to Claude.

5. **Let Claude Execute**

   Claude will:
   - Write a Python script for data analysis
   - Write a Python script for visualization
   - Execute the scripts using bash/python
   - Save outputs to `code-approach/output/`

#### Option B: Using Claude Code CLI

1. **Navigate to Directory**
   ```bash
   cd experiments/data-analysis/code-approach
   ```

2. **Start Claude Code**
   ```bash
   claude
   ```

3. **Paste the Prompt**

   Paste the content from `CLAUDE.md` into the Claude Code session.

4. **Claude Executes**

   Claude will write and run scripts, saving outputs to `output/`.

### Token Measurement

For Claude Code CLI:
- Check the session logs for API calls
- Use the built-in token counter if available
- Or instrument the CLI to capture API responses

---

## Metrics to Collect

For each experiment, collect the following metrics:

### Per API Call
- Input tokens
- Output tokens
- Total tokens per call
- Tool/function calls made

### Aggregate Metrics
- Total number of API calls
- Total input tokens (sum of all calls)
- Total output tokens (sum of all calls)
- Total tokens (input + output)
- Execution time (start to finish)

### Comparison Metrics
Calculate:
- Token difference (MCP vs Code approach)
- API call difference
- Efficiency ratio (tokens per output file)

---

## Expected Results

### MCP Approach Expected Behavior
- **Fewer API calls** (MCP tools handle processing)
- **Smaller context** (data processed server-side)
- **More tool calls** (3-4 tools × multiple invocations)
- **Less reasoning tokens** (less analysis in conversation)

### Code Approach Expected Behavior
- **More API calls** (writing scripts, running them, debugging)
- **Larger context** (code in conversation history)
- **Fewer tool calls** (mainly Read, Write, Bash)
- **More reasoning tokens** (Claude reasons about code structure)

---

## Troubleshooting

### MCP Approach Issues

**MCP server not loading:**
- Check absolute path in `claude_desktop_config.json`
- Ensure `server.js` has correct permissions
- Check Claude Desktop logs

**Python errors in visualizations:**
- Install required packages: `pip3 install matplotlib seaborn numpy`
- Ensure `python3` command is available in PATH

### Code Approach Issues

**Skills not activating:**
- Verify directory structure: `.claude/skills/skill-name/SKILL.md`
- Check frontmatter has `name:` and `description:` fields
- Ensure working directory is set to `code-approach/`

**Script execution errors:**
- Install pandas: `pip3 install pandas`
- Check Python is available: `python3 --version`
- Verify CSV file path is correct

---

## Next Steps

After running both experiments:

1. Collect token metrics from both runs
2. Compare the results
3. Analyze which approach is more efficient
4. Document findings in `RESULTS.md`

## Automation (TODO)

A metrics collection and automation script is planned to:
- Run both experiments automatically
- Capture token metrics
- Generate comparison reports
- Save results to JSON/CSV
