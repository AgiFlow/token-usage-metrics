#!/usr/bin/env node

/**
 * Sessions Comparison - Visualize and Compare Sessions
 * Creates line charts showing token usage across API calls and sessions
 * Automatically processes all experiments and methods in clean_data/experiments/
 *
 * Usage: node sessions-comparison.js
 *
 * Reads from: clean_data/experiments/
 * Outputs to: visualizations/
 */

const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

const CLEAN_DATA_ROOT = path.join(__dirname, 'data', 'experiments');

/**
 * Read all JSONL files and extract metrics
 */
function loadSessionMetrics(methodDir) {
  const files = fs.readdirSync(methodDir);
  const jsonlFiles = files.filter(f => f.endsWith('.jsonl'));

  console.log(`  Found ${jsonlFiles.length} session files`);

  const sessions = [];

  for (const file of jsonlFiles) {
    const sessionName = path.basename(file, '.jsonl');
    const filePath = path.join(methodDir, file);
    const content = fs.readFileSync(filePath, 'utf-8');

    const calls = content
      .split('\n')
      .filter(line => line.trim())
      .map(line => JSON.parse(line))
      .filter(call => call.parsedMessage && call.parsedMessage.usage);

    if (calls.length > 0) {
      sessions.push({
        name: sessionName,
        calls: calls.map(call => {
          const usage = call.parsedMessage.usage;
          const inputTokens = usage.input_tokens || 0;
          const outputTokens = usage.output_tokens || 0;
          const cacheCreationTokens = usage.cache_creation_input_tokens || 0;
          const cacheReadTokens = usage.cache_read_input_tokens || 0;

          // Total input = regular input + cache creation + cache read
          const totalInputTokens = inputTokens + cacheCreationTokens + cacheReadTokens;
          const totalTokens = totalInputTokens + outputTokens;

          return {
            timestamp: call.timestamp,
            inputTokens: totalInputTokens,
            outputTokens,
            totalTokens,
            model: call.parsedMessage.model,
            stopReason: call.parsedMessage.stop_reason,
          };
        })
      });

      console.log(`    ${sessionName}: ${calls.length} API calls`);
    }
  }

  return sessions;
}

/**
 * Generate Python script for visualization
 */
function generateVisualizationScript(sessions, experimentName, methodName, vizDir) {
  const pythonScript = `
import matplotlib.pyplot as plt
import numpy as np
import json

# Session data
sessions = ${JSON.stringify(sessions, null, 2)}

# Set up the plot style
plt.style.use('seaborn-v0_8-darkgrid')
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 12))

# Colors for different sessions
colors = plt.cm.tab10(np.linspace(0, 1, len(sessions)))

# Plot 1: Total Input Tokens per Request (includes cache)
for idx, session in enumerate(sessions):
    session_name = session['name']
    input_tokens = [call['inputTokens'] for call in session['calls']]
    request_numbers = list(range(1, len(input_tokens) + 1))

    ax1.plot(request_numbers, input_tokens, marker='o', label=session_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax1.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax1.set_ylabel('Input Tokens', fontsize=12, fontweight='bold')
ax1.set_title('Total Input Tokens per API Request\\n(includes cache creation & cache read)',
              fontsize=14, fontweight='bold', pad=20)
ax1.legend(loc='best', fontsize=10)
ax1.grid(True, alpha=0.3)

# Plot 2: Output Tokens per Request
for idx, session in enumerate(sessions):
    session_name = session['name']
    output_tokens = [call['outputTokens'] for call in session['calls']]
    request_numbers = list(range(1, len(output_tokens) + 1))

    ax2.plot(request_numbers, output_tokens, marker='s', label=session_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax2.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax2.set_ylabel('Output Tokens', fontsize=12, fontweight='bold')
ax2.set_title('Output Tokens per API Request', fontsize=14, fontweight='bold', pad=20)
ax2.legend(loc='best', fontsize=10)
ax2.grid(True, alpha=0.3)

# Plot 3: Total Tokens per Request
for idx, session in enumerate(sessions):
    session_name = session['name']
    total_tokens = [call['totalTokens'] for call in session['calls']]
    request_numbers = list(range(1, len(total_tokens) + 1))

    ax3.plot(request_numbers, total_tokens, marker='D', label=session_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax3.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax3.set_ylabel('Total Tokens', fontsize=12, fontweight='bold')
ax3.set_title('Total Tokens per API Request\\n(Total Input + Output)',
              fontsize=14, fontweight='bold', pad=20)
ax3.legend(loc='best', fontsize=10)
ax3.grid(True, alpha=0.3)

# Overall title
fig.suptitle(f'${experimentName} - ${methodName}\\nToken Usage Across Sessions',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('${vizDir}/token_usage_per_request.png', dpi=300, bbox_inches='tight')
print("✓ Saved: token_usage_per_request.png")

# Create summary statistics
print("\\n" + "="*80)
print("SUMMARY STATISTICS")
print("="*80)

for session in sessions:
    session_name = session['name']
    calls = session['calls']

    total_input = sum(call['inputTokens'] for call in calls)
    total_output = sum(call['outputTokens'] for call in calls)
    total_tokens = sum(call['totalTokens'] for call in calls)

    avg_input = total_input / len(calls)
    avg_output = total_output / len(calls)
    avg_total = total_tokens / len(calls)

    print(f"\\n{session_name}:")
    print(f"  API Calls:        {len(calls)}")
    print(f"  Total Input:      {total_input:,} tokens (includes cache)")
    print(f"  Total Output:     {total_output:,} tokens")
    print(f"  Total Tokens:     {total_tokens:,} tokens")
    print(f"  Avg Input/Call:   {avg_input:.1f} tokens")
    print(f"  Avg Output/Call:  {avg_output:.1f} tokens")
    print(f"  Avg Total/Call:   {avg_total:.1f} tokens")

print("\\n" + "="*80)
`;

  return pythonScript;
}

/**
 * Generate cumulative token usage visualization
 */
function generateCumulativeScript(sessions, experimentName, methodName, vizDir) {
  const pythonScript = `
import matplotlib.pyplot as plt
import numpy as np

# Session data
sessions = ${JSON.stringify(sessions, null, 2)}

# Set up the plot style
plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots(1, 1, figsize=(14, 8))

# Colors for different sessions
colors = plt.cm.tab10(np.linspace(0, 1, len(sessions)))

# Plot cumulative tokens
for idx, session in enumerate(sessions):
    session_name = session['name']
    total_tokens = [call['totalTokens'] for call in session['calls']]

    # Calculate cumulative sum
    cumulative = np.cumsum(total_tokens)
    request_numbers = list(range(1, len(cumulative) + 1))

    ax.plot(request_numbers, cumulative, marker='o', label=session_name,
            color=colors[idx], linewidth=2.5, markersize=7, alpha=0.8)

ax.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax.set_ylabel('Cumulative Tokens', fontsize=12, fontweight='bold')
ax.set_title(f'${experimentName} - ${methodName}\\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('${vizDir}/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
`;

  return pythonScript;
}

/**
 * Process a single experiment/method combination
 */
function processMethod(experimentName, methodName, methodDir, vizDir) {
  console.log(`\n${experimentName}/${methodName}:`);

  // Load session metrics
  const sessions = loadSessionMetrics(methodDir);

  if (sessions.length === 0) {
    console.log('  No sessions with valid metrics found - skipping\n');
    return;
  }

  console.log(`  Generating visualizations for ${sessions.length} sessions...`);

  // Create visualization directory
  fs.mkdirSync(vizDir, { recursive: true });

  // Generate Python scripts
  const perRequestScript = generateVisualizationScript(sessions, experimentName, methodName, vizDir);
  const cumulativeScript = generateCumulativeScript(sessions, experimentName, methodName, vizDir);

  // Write Python scripts
  const perRequestScriptPath = path.join(vizDir, 'plot_per_request.py');
  const cumulativeScriptPath = path.join(vizDir, 'plot_cumulative.py');

  fs.writeFileSync(perRequestScriptPath, perRequestScript);
  fs.writeFileSync(cumulativeScriptPath, cumulativeScript);

  // Execute Python scripts
  const pythonCmd = path.join(__dirname, 'venv', 'bin', 'python3');

  // Run per-request visualization
  const perRequest = spawn(pythonCmd, [perRequestScriptPath]);

  perRequest.stdout.on('data', (data) => {
    process.stdout.write(data);
  });

  perRequest.stderr.on('data', (data) => {
    process.stderr.write(data);
  });

  perRequest.on('close', (code) => {
    if (code === 0) {
      // Run cumulative visualization
      const cumulative = spawn(pythonCmd, [cumulativeScriptPath]);

      cumulative.stdout.on('data', (data) => {
        process.stdout.write(data);
      });

      cumulative.stderr.on('data', (data) => {
        process.stderr.write(data);
      });

      cumulative.on('close', (code2) => {
        if (code2 === 0) {
          console.log(`  ✓ Visualizations saved to: ${vizDir}\n`);
        } else {
          console.error('  ✗ Error running cumulative visualization script\n');
        }
      });
    } else {
      console.error('  ✗ Error running per-request visualization script\n');
    }
  });
}

/**
 * Main function
 */
function main() {
  console.log(`
=============================================================================
Sessions Comparison - Visualize Token Usage Across All Sessions
=============================================================================
Data Source: ${CLEAN_DATA_ROOT}
=============================================================================
`);

  // Validate paths
  if (!fs.existsSync(CLEAN_DATA_ROOT)) {
    console.error(`Error: Data directory not found: ${CLEAN_DATA_ROOT}`);
    console.error('Please run clean-data.js first to generate clean data.');
    process.exit(1);
  }

  // Process all experiments
  const experiments = fs.readdirSync(CLEAN_DATA_ROOT);

  for (const experiment of experiments) {
    const experimentPath = path.join(CLEAN_DATA_ROOT, experiment);
    if (!fs.statSync(experimentPath).isDirectory()) continue;

    const methods = fs.readdirSync(experimentPath);

    for (const method of methods) {
      const methodPath = path.join(experimentPath, method);
      if (!fs.statSync(methodPath).isDirectory()) continue;

      const vizDir = path.join(__dirname, 'visualizations', experiment, method);
      processMethod(experiment, method, methodPath, vizDir);
    }
  }

  console.log('=============================================================================');
  console.log('✓ All visualizations complete!');
  console.log('=============================================================================\n');
}

main();
