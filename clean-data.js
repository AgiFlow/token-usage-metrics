#!/usr/bin/env node

/**
 * Clean Data Script
 * Removes PII from experiment logs and converts to clean JSONL format
 *
 * Usage: node clean-data.js
 *
 * Reads from: raw-data/experiments/
 * Writes to: data/experiments/
 */

const fs = require('fs');
const path = require('path');

const DATA_DIR = path.join(__dirname, 'raw-data', 'experiments');
const CLEAN_DATA_DIR = path.join(__dirname, 'data', 'experiments');

// PII patterns to redact
const PII_PATTERNS = {
  // API keys and tokens
  apiKey: /x-api-key['":\s]+[a-zA-Z0-9_-]+/gi,
  authorization: /authorization['":\s]+Bearer\s+[a-zA-Z0-9_-]+/gi,
  anthropicKey: /sk-ant-[a-zA-Z0-9_-]+/gi,

  // Email addresses
  email: /[\w\.-]+@[\w\.-]+\.\w+/gi,

  // Phone numbers (various formats)
  phone: /(\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}/gi,

  // Specific workspace directory
  workspaceDir: /\/Users\/vuongngo\/workspace/gi,

  // User IDs and message IDs in content
  userId: /"user_id":"[^"]+"/gi,
  userIdValue: /user_[a-f0-9]{64}_account_[a-f0-9-]+_session_[a-f0-9-]+/gi,
  accountId: /account_[a-f0-9-]+/gi,
  sessionId: /session_[a-f0-9-]+/gi,
  messageId: /(msg_|req_)[a-zA-Z0-9]+/gi,

  // OS/System information
  osVersion: /(Darwin|Windows NT|Linux)\s+[\d\.]+/gi,
  userAgent: /user-agent['":\s]+[^\n\r"]+/gi,
};

// Fields to remove entirely from request/response
const FIELDS_TO_REMOVE = [
  'x-api-key',
  'authorization',
  'cookie',
  'set-cookie',
];

/**
 * Redact PII from a string
 */
function redactPII(text) {
  if (typeof text !== 'string') return text;

  let cleaned = text;

  // Replace workspace directory
  cleaned = cleaned.replace(PII_PATTERNS.workspaceDir, '/workspace');

  // Replace API keys and tokens
  cleaned = cleaned.replace(PII_PATTERNS.apiKey, 'x-api-key: [REDACTED]');
  cleaned = cleaned.replace(PII_PATTERNS.authorization, 'authorization: Bearer [REDACTED]');
  cleaned = cleaned.replace(PII_PATTERNS.anthropicKey, 'sk-ant-[REDACTED]');

  // Replace email addresses
  cleaned = cleaned.replace(PII_PATTERNS.email, '[EMAIL]');

  // Replace phone numbers
  cleaned = cleaned.replace(PII_PATTERNS.phone, '[PHONE]');

  // Replace user IDs and message IDs
  cleaned = cleaned.replace(PII_PATTERNS.userId, '"user_id":"[REDACTED]"');
  cleaned = cleaned.replace(PII_PATTERNS.userIdValue, '[USER_ID_REDACTED]');
  cleaned = cleaned.replace(PII_PATTERNS.accountId, '[ACCOUNT_ID]');
  cleaned = cleaned.replace(PII_PATTERNS.sessionId, '[SESSION_ID]');
  cleaned = cleaned.replace(PII_PATTERNS.messageId, '[ID_REDACTED]');

  // Replace OS/System information
  cleaned = cleaned.replace(PII_PATTERNS.osVersion, '[OS_VERSION]');
  cleaned = cleaned.replace(PII_PATTERNS.userAgent, 'user-agent: [REDACTED]');

  return cleaned;
}

/**
 * Clean headers object
 */
function cleanHeaders(headers) {
  if (!headers || typeof headers !== 'object') return headers;

  const cleaned = {};
  for (const [key, value] of Object.entries(headers)) {
    const lowerKey = key.toLowerCase();
    if (FIELDS_TO_REMOVE.includes(lowerKey)) {
      cleaned[key] = '[REDACTED]';
    } else {
      cleaned[key] = redactPII(value);
    }
  }
  return cleaned;
}

/**
 * Clean request/response body
 */
function cleanBody(body) {
  if (!body) return body;

  if (typeof body === 'string') {
    return redactPII(body);
  }

  if (Array.isArray(body)) {
    return body.map(item => cleanBody(item));
  }

  if (typeof body === 'object') {
    const cleaned = {};
    for (const [key, value] of Object.entries(body)) {
      if (typeof value === 'string') {
        cleaned[key] = redactPII(value);
      } else if (typeof value === 'object' || Array.isArray(value)) {
        cleaned[key] = cleanBody(value);
      } else {
        cleaned[key] = value;
      }
    }
    return cleaned;
  }

  return body;
}

/**
 * Parse log file and extract API calls
 */
function parseLogFile(logFilePath) {
  const content = fs.readFileSync(logFilePath, 'utf-8');
  const entries = content.split('='.repeat(80)).filter(e => e.trim());

  const apiCalls = [];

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
        const isMessagesAPI = data.url && data.url.includes('api.anthropic.com/v1/messages');
        if (!isMessagesAPI) continue;

        // Clean the API call data
        const cleanedCall = {
          timestamp: lines[0].match(/\[(.*?)\]/)?.[1],
          eventType: eventLine.includes('FETCH_RESPONSE') ? 'FETCH_RESPONSE' : 'HTTP_RESPONSE',
          url: data.url,
          method: data.method,
          status: data.status,
          duration: data.duration,
          requestHeaders: cleanHeaders(data.requestHeaders),
          responseHeaders: cleanHeaders(data.responseHeaders),
        };

        // Keep request body but clean PII from it
        if (data.requestBody) {
          if (typeof data.requestBody === 'object') {
            cleanedCall.requestBody = cleanBody(data.requestBody);
          } else if (typeof data.requestBody === 'string') {
            cleanedCall.requestBody = redactPII(data.requestBody);
          } else {
            cleanedCall.requestBody = data.requestBody;
          }
        }

        // Include parsed message with cleaned content
        if (data.parsedMessage) {
          cleanedCall.parsedMessage = {
            id: '[REDACTED]', // Redact message ID
            model: data.parsedMessage.model,
            role: data.parsedMessage.role,
            stop_reason: data.parsedMessage.stop_reason,
            usage: {
              input_tokens: data.parsedMessage.usage?.input_tokens || 0,
              output_tokens: data.parsedMessage.usage?.output_tokens || 0,
              cache_creation_input_tokens: data.parsedMessage.usage?.cache_creation_input_tokens || 0,
              cache_read_input_tokens: data.parsedMessage.usage?.cache_read_input_tokens || 0,
            },
            // Keep content but clean PII from it
            content: cleanBody(data.parsedMessage.content),
          };
        }

        apiCalls.push(cleanedCall);
      }
    } catch (e) {
      // Skip invalid entries
      console.error(`Error parsing entry: ${e.message}`);
    }
  }

  return apiCalls;
}

/**
 * Process a single experiment method directory
 */
function processMethodDir(experimentName, methodName, methodPath, outputPath) {
  console.log(`\nProcessing: ${experimentName}/${methodName}`);

  const files = fs.readdirSync(methodPath);
  const logFiles = files.filter(f => f.endsWith('.log'));
  const jsonFiles = files.filter(f => f.endsWith('.json'));

  console.log(`  Found ${logFiles.length} log files, ${jsonFiles.length} JSON files`);

  // Create output directory
  fs.mkdirSync(outputPath, { recursive: true });

  // Process each log file
  for (const logFile of logFiles) {
    const logPath = path.join(methodPath, logFile);
    const sessionName = path.basename(logFile, '.log');

    console.log(`  Processing log: ${sessionName}`);

    try {
      const apiCalls = parseLogFile(logPath);

      // Write as JSONL (one JSON object per line)
      const jsonlPath = path.join(outputPath, `${sessionName}.jsonl`);
      const jsonlLines = apiCalls.map(call => JSON.stringify(call)).join('\n');
      fs.writeFileSync(jsonlPath, jsonlLines);

      console.log(`    ✓ Cleaned ${apiCalls.length} API calls → ${sessionName}.jsonl`);
    } catch (error) {
      console.error(`    ✗ Error processing ${logFile}: ${error.message}`);
    }
  }

  // Copy and clean JSON metric files
  for (const jsonFile of jsonFiles) {
    const jsonPath = path.join(methodPath, jsonFile);
    const sessionName = path.basename(jsonFile, '.json');

    try {
      const metrics = JSON.parse(fs.readFileSync(jsonPath, 'utf-8'));

      // Clean metrics (remove detailed call data, keep summary)
      const cleanedMetrics = {
        experimentName: metrics.experimentName,
        methodName: metrics.methodName,
        sessionName: metrics.sessionName,
        timestamp: metrics.timestamp,
        duration: metrics.duration,
        durationMs: metrics.durationMs,
        apiCalls: metrics.apiCalls,
        totalInputTokens: metrics.totalInputTokens,
        totalOutputTokens: metrics.totalOutputTokens,
        totalTokens: metrics.totalTokens,
        // Keep call summaries but remove detailed info
        callSummary: metrics.calls ? metrics.calls.map(call => ({
          timestamp: call.timestamp,
          model: call.model,
          inputTokens: call.inputTokens,
          outputTokens: call.outputTokens,
          totalTokens: call.totalTokens,
          duration: call.duration,
          stopReason: call.stopReason,
        })) : [],
      };

      const cleanJsonPath = path.join(outputPath, jsonFile);
      fs.writeFileSync(cleanJsonPath, JSON.stringify(cleanedMetrics, null, 2));

      console.log(`    ✓ Cleaned metrics → ${jsonFile}`);
    } catch (error) {
      console.error(`    ✗ Error processing ${jsonFile}: ${error.message}`);
    }
  }
}

/**
 * Main function
 */
function main() {
  console.log('=============================================================================');
  console.log('Clean Data Script - Remove PII and Convert to JSONL');
  console.log('=============================================================================');
  console.log(`Source:      ${DATA_DIR}`);
  console.log(`Destination: ${CLEAN_DATA_DIR}`);
  console.log('=============================================================================\n');

  if (!fs.existsSync(DATA_DIR)) {
    console.error('Error: Data directory not found:', DATA_DIR);
    process.exit(1);
  }

  // Create clean data directory
  fs.mkdirSync(CLEAN_DATA_DIR, { recursive: true });

  // Process all experiments
  const experiments = fs.readdirSync(DATA_DIR);

  for (const experiment of experiments) {
    const experimentPath = path.join(DATA_DIR, experiment);
    if (!fs.statSync(experimentPath).isDirectory()) continue;

    const methods = fs.readdirSync(experimentPath);

    for (const method of methods) {
      const methodPath = path.join(experimentPath, method);
      if (!fs.statSync(methodPath).isDirectory()) continue;

      const outputPath = path.join(CLEAN_DATA_DIR, experiment, method);
      processMethodDir(experiment, method, methodPath, outputPath);
    }
  }

  console.log('\n=============================================================================');
  console.log('✓ Data cleaning complete!');
  console.log('=============================================================================\n');
}

main();
