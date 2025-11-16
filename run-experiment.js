#!/usr/bin/env node

/**
 * Experiment Runner
 * Runs Claude Code experiments and collects token metrics
 *
 * Usage: node run-experiment.js <experiment-name> <method-name> [session-name] [prompt-file]
 * Example: node run-experiment.js data-analysis mcp-approach session-1
 * Example: node run-experiment.js data-analysis code-approach my-test CLAUDE.md
 */

const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const pty = require('node-pty');

// Parse arguments
const experimentName = process.argv[2];
const methodName = process.argv[3];
const sessionName = process.argv[4] || `session-${new Date().toISOString().replace(/[:.]/g, '-')}`;
const promptFile = process.argv[5] || 'CLAUDE.md';

if (!experimentName || !methodName) {
  console.error('Usage: node run-experiment.js <experiment-name> <method-name> [session-name] [prompt-file]');
  console.error('Example: node run-experiment.js data-analysis mcp-approach session-1');
  process.exit(1);
}

// Paths
const experimentsDir = path.join(__dirname, 'experiments', experimentName, methodName);
const promptPath = path.join(experimentsDir, promptFile);
const dataDir = path.join(__dirname, 'raw-data', 'experiments', experimentName, methodName);
const networkLogPath = path.resolve(__dirname, 'networkLog.js');

// Validate paths
if (!fs.existsSync(experimentsDir)) {
  console.error(`Error: Experiment directory not found: ${experimentsDir}`);
  process.exit(1);
}

if (!fs.existsSync(promptPath)) {
  console.error(`Error: Prompt file not found: ${promptPath}`);
  process.exit(1);
}

// Create data directory
fs.mkdirSync(dataDir, { recursive: true });

// Session files - use session name for all files
const networkLogFile = path.join(dataDir, `${sessionName}.log`);
const metricsFile = path.join(dataDir, `${sessionName}.json`);

console.log(`
=============================================================================
Experiment Runner
=============================================================================
Experiment:  ${experimentName}
Method:      ${methodName}
Session:     ${sessionName}
Prompt:      ${promptFile}
Working Dir: ${experimentsDir}
Data Dir:    ${dataDir}
=============================================================================
`);

// Read prompt (for reference only - user will paste it manually)
const promptContent = fs.readFileSync(promptPath, 'utf-8');

console.log('\n=============================================================================');
console.log('PROMPT TO PASTE:');
console.log('=============================================================================');
console.log(promptContent);
console.log('=============================================================================\n');

// Detect Claude binary
function detectClaudeType() {
  const claudeBin = process.env.CLAUDE_BIN || 'claude';
  return { command: 'npx', args: ['-y', '@anthropic-ai/claude-code'], isNpmPackage: true };
}

const { command: CLAUDE_BIN, args: CLAUDE_ARGS } = detectClaudeType();

// Terminal size (use actual terminal size or fallback)
const cols = process.stdout.isTTY ? process.stdout.columns : 120;
const rows = process.stdout.isTTY ? process.stdout.rows : 30;

// Node options with networkLog hook
let nodeOptions = process.env.NODE_OPTIONS || '';
if (!nodeOptions.includes(networkLogPath)) {
  nodeOptions = `${nodeOptions} --require "${networkLogPath}"`.trim();
}

// Spawn PTY process
const spawnEnv = {
  ...process.env,
  TERM: 'xterm-256color',
  COLORTERM: 'truecolor',

  // Enable networkLog hook
  NETLOG_ENABLE: 'true',
  NETLOG_DEBUG: 'true',
  NETLOG_DIR: dataDir,
  LOG_FILE: `${sessionName}.log`,

  // Node.js options with hooks
  NODE_OPTIONS: nodeOptions,
};

console.log('Starting Claude Code...\n');

const term = pty.spawn(CLAUDE_BIN, CLAUDE_ARGS, {
  name: 'xterm-256color',
  cols,
  rows,
  cwd: experimentsDir,
  env: spawnEnv,
});

let exiting = false;
let startTime = Date.now();

// Handle PTY data
term.onData((data) => {
  process.stdout.write(data);
});

// Handle PTY exit
term.onExit(({ exitCode, signal }) => {
  const endTime = Date.now();
  const duration = endTime - startTime;

  restoreStdin();

  console.log(`\n\n=============================================================================`);
  console.log(`Experiment completed in ${(duration / 1000).toFixed(2)}s`);
  console.log(`=============================================================================\n`);

  // Parse network log and extract metrics
  setTimeout(() => {
    parseMetrics(networkLogFile, metricsFile, duration);
    process.exit(exitCode || 0);
  }, 500);
});

// Setup stdin forwarding for user interaction
function setupStdin() {
  if (!process.stdin.isTTY) return;

  process.stdin.setRawMode(true);
  process.stdin.resume();
  process.stdin.setEncoding('utf8');
  process.stdin.on('data', onStdinData);
}

function restoreStdin() {
  if (!process.stdin.isTTY) return;

  try {
    process.stdin.removeListener('data', onStdinData);
    process.stdin.setRawMode(false);
    process.stdin.pause();
  } catch {
    /* ignore */
  }
}

function onStdinData(data) {
  // Handle Ctrl+D to exit
  if (data === '\u0004') {
    exiting = true;
    term.write('\x04');
    return;
  }

  // Forward all input to PTY
  term.write(data);
}

// Resize handling
if (process.stdout.isTTY) {
  process.stdout.on('resize', () => {
    try {
      term.resize(process.stdout.columns, process.stdout.rows);
    } catch {
      /* ignore */
    }
  });
}

setupStdin();

// Parse network log and extract metrics
function parseMetrics(networkLogPath, metricsPath, duration) {
  console.log('Parsing network logs...');

  if (!fs.existsSync(networkLogPath)) {
    console.error('Warning: Network log file not found');
    return;
  }

  try {
    const logContent = fs.readFileSync(networkLogPath, 'utf-8');
    const entries = logContent.split('='.repeat(80)).filter(e => e.trim());

    const apiCalls = [];
    let totalInputTokens = 0;
    let totalOutputTokens = 0;
    let totalTokens = 0;

    for (const entry of entries) {
      try {
        const lines = entry.trim().split('\n');
        if (lines.length < 2) continue;

        const eventLine = lines[0];
        const jsonStart = entry.indexOf('{');
        if (jsonStart === -1) continue;

        const jsonStr = entry.substring(jsonStart);
        const data = JSON.parse(jsonStr);

        if (eventLine.includes('FETCH_RESPONSE') || eventLine.includes('HTTP_RESPONSE')) {
          // Only log Claude API messages calls with claude-sonnet-4-5-20250929 model
          const isMessagesAPI = data.url && data.url.includes('api.anthropic.com/v1/messages');

          if (!isMessagesAPI) continue;

          // Check if request body has the correct model
          let hasCorrectModel = false;
          if (data.requestBody) {
            if (typeof data.requestBody === 'object' && data.requestBody.model === 'claude-sonnet-4-5-20250929') {
              hasCorrectModel = true;
            } else if (typeof data.requestBody === 'string' && data.requestBody.includes('claude-sonnet-4-5-20250929')) {
              hasCorrectModel = true;
            }
          }

          if (!hasCorrectModel) continue;

          const call = {
            timestamp: lines[0].match(/\[(.*?)\]/)?.[1],
            url: data.url,
            method: data.method,
            status: data.status,
            duration: data.duration,
          };

          // Extract token usage from parsed message
          if (data.parsedMessage && data.parsedMessage.usage) {
            call.inputTokens = data.parsedMessage.usage.input_tokens || 0;
            call.outputTokens = data.parsedMessage.usage.output_tokens || 0;
            call.totalTokens = call.inputTokens + call.outputTokens;

            totalInputTokens += call.inputTokens;
            totalOutputTokens += call.outputTokens;
            totalTokens += call.totalTokens;
          }

          // Extract model and message info
          if (data.parsedMessage) {
            call.model = data.parsedMessage.model;
            call.messageId = data.parsedMessage.id;
            call.stopReason = data.parsedMessage.stop_reason;
          }

          apiCalls.push(call);
        }
      } catch (e) {
        // Skip invalid entries
      }
    }

    const metrics = {
      experimentName,
      methodName,
      sessionName,
      timestamp: new Date().toISOString(),
      duration: `${(duration / 1000).toFixed(2)}s`,
      durationMs: duration,
      apiCalls: apiCalls.length,
      totalInputTokens,
      totalOutputTokens,
      totalTokens,
      calls: apiCalls,
    };

    fs.writeFileSync(metricsPath, JSON.stringify(metrics, null, 2));

    console.log('\n=============================================================================');
    console.log('METRICS SUMMARY');
    console.log('=============================================================================');
    console.log(`Total API Calls:    ${metrics.apiCalls}`);
    console.log(`Total Input Tokens:  ${metrics.totalInputTokens.toLocaleString()}`);
    console.log(`Total Output Tokens: ${metrics.totalOutputTokens.toLocaleString()}`);
    console.log(`Total Tokens:        ${metrics.totalTokens.toLocaleString()}`);
    console.log(`Duration:            ${metrics.duration}`);
    console.log('=============================================================================');
    console.log(`\nMetrics saved to: ${metricsPath}`);
    console.log(`Network log: ${networkLogPath}\n`);

  } catch (error) {
    console.error('Error parsing metrics:', error.message);
  }
}

// Graceful shutdown
function handleSignal(sig) {
  if (exiting) return;
  exiting = true;

  console.log(`\n[${sig}] Shutting down...`);

  restoreStdin();

  try {
    term.kill();
  } catch {
    /* ignore */
  }

  process.exit(0);
}

process.on('SIGINT', () => handleSignal('SIGINT'));
process.on('SIGTERM', () => handleSignal('SIGTERM'));
