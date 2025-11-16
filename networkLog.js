/**
 * Network Logging Hook for Claude API
 * Intercepts HTTP/HTTPS and fetch requests and logs them to a file
 */

const Module = require('module');
const fs = require('fs');
const path = require('path');

// Configuration from environment variables
const ENABLE = process.env.NETLOG_ENABLE === 'true';
const DEBUG = process.env.NETLOG_DEBUG === 'true';
const LOG_DIR = process.env.NETLOG_DIR || path.join(process.cwd(), 'logs');
const LOG_FILE_NAME = process.env.LOG_FILE || 'network.log';
const LOG_FILE = path.join(LOG_DIR, LOG_FILE_NAME);

if (!ENABLE) {
  module.exports = {};
  return;
}

// Ensure log directory exists
try {
  fs.mkdirSync(LOG_DIR, { recursive: true });
} catch (err) {
  // Silent fail
}

// Initialize log file
const logStream = fs.createWriteStream(LOG_FILE, { flags: 'a' });

// Parse SSE stream to extract final message
function parseSSEStream(sseText) {
  try {
    const lines = sseText.split('\n');
    let fullText = '';
    let usage = null;
    let model = null;
    let messageId = null;
    let stopReason = null;

    for (const line of lines) {
      if (line.startsWith('data: ')) {
        try {
          // Extract JSON, trimming whitespace
          const jsonStr = line.substring(6).trim();
          if (!jsonStr) continue;

          const data = JSON.parse(jsonStr);

          // Extract message metadata and initial usage
          if (data.type === 'message_start' && data.message) {
            model = data.message.model;
            messageId = data.message.id;
            if (data.message.usage) {
              usage = data.message.usage;
            }
          }

          // Extract text deltas
          if (data.type === 'content_block_delta' && data.delta?.type === 'text_delta') {
            fullText += data.delta.text;
          }

          // Extract final usage and stop reason from message_delta
          // This has the complete token counts
          if (data.type === 'message_delta') {
            if (data.delta?.stop_reason) {
              stopReason = data.delta.stop_reason;
            }
            // Override with final usage from message_delta
            if (data.usage) {
              usage = data.usage;
            }
          }
        } catch (e) {
          // Skip invalid JSON lines - but log for debugging if needed
          // console.error('Failed to parse SSE line:', e.message);
        }
      }
    }

    // Return null if we didn't get essential data
    if (!messageId || !usage) {
      return null;
    }

    return {
      id: messageId,
      model: model,
      role: 'assistant',
      content: fullText,
      stop_reason: stopReason,
      usage: usage
    };
  } catch (e) {
    return null;
  }
}

// Filter sensitive headers
function filterSensitiveHeaders(headers) {
  if (!headers || typeof headers !== 'object') {
    return headers;
  }

  const filtered = {};
  const sensitiveKeys = ['authorization', 'x-api-key', 'api-key', 'cookie', 'set-cookie'];

  for (const [key, value] of Object.entries(headers)) {
    const lowerKey = key.toLowerCase();
    if (sensitiveKeys.includes(lowerKey)) {
      filtered[key] = '[REDACTED]';
    } else {
      filtered[key] = value;
    }
  }

  return filtered;
}

// Log function
function log(eventType, data) {
  try {
    const timestamp = new Date().toISOString();
    const separator = '='.repeat(80);

    // Filter sensitive headers
    if (data.requestHeaders) {
      data.requestHeaders = filterSensitiveHeaders(data.requestHeaders);
    }
    if (data.responseHeaders) {
      data.responseHeaders = filterSensitiveHeaders(data.responseHeaders);
    }

    // If this is a response with SSE stream, parse it
    if ((eventType === 'HTTP_RESPONSE' || eventType === 'FETCH_RESPONSE') && data.responseBody && typeof data.responseBody === 'string') {
      if (data.responseBody.includes('event: message_start') || data.responseBody.includes('event: content_block_delta')) {
        const parsed = parseSSEStream(data.responseBody);
        if (parsed && parsed.content) {
          data.parsedMessage = parsed;
          data.responseBody = '[SSE stream - see parsedMessage]';
        }
      }
    }

    const entry = `
${separator}
[${timestamp}] ${eventType}
${JSON.stringify(data, null, 2)}
${separator}
`;

    logStream.write(entry);
  } catch (err) {
    // Silent fail - don't break the application
  }
}

// Skip initial log entry - not needed
// log('HOOK_LOADED', { ... });

// Instrument global fetch API
if (typeof global.fetch === 'function') {
  const originalFetch = global.fetch;

  global.fetch = async function(url, options = {}) {
    // Extract request URL first to check if we should ignore it
    const requestUrl = typeof url === 'string' ? url : url.url || url.href;

    // Ignore non-API requests
    if (requestUrl.includes('localhost') ||
        requestUrl.includes('127.0.0.1') ||
        requestUrl.includes('registry.npmjs.org') ||
        requestUrl.includes('registry.yarnpkg.com') ||
        requestUrl.includes('npm.pkg.github.com') ||
        requestUrl.startsWith('data:') ||
        requestUrl.startsWith('blob:')) {
      return await originalFetch.apply(this, arguments);
    }

    // Only log Anthropic API calls
    if (!requestUrl.includes('api.anthropic.com')) {
      return await originalFetch.apply(this, arguments);
    }

    try {
      const startTime = Date.now();
      const requestId = Math.random().toString(36).substring(7);

      const method = options.method || 'GET';
      const requestHeaders = {};

      // Extract headers
      if (options.headers) {
        if (options.headers instanceof Headers) {
          options.headers.forEach((value, key) => {
            requestHeaders[key] = value;
          });
        } else if (typeof options.headers === 'object') {
          Object.assign(requestHeaders, options.headers);
        }
      }

      // Capture request body
      let requestBody = null;
      if (options.body) {
        if (typeof options.body === 'string') {
          requestBody = options.body;
          try {
            requestBody = JSON.parse(options.body);
          } catch (e) {
            // Keep as string if not JSON
          }
        } else {
          try {
            requestBody = JSON.stringify(options.body);
          } catch (e) {
            requestBody = '[unable to stringify]';
          }
        }
      }

      // Only log if model is claude-sonnet-4-5-20250929
      if (requestBody) {
        const model = typeof requestBody === 'object' ? requestBody.model : null;
        if (model && model !== 'claude-sonnet-4-5-20250929') {
          // Skip logging non-sonnet-4-5 models
          return await originalFetch.apply(this, arguments);
        }
      }

      // Call original fetch
      const response = await originalFetch.apply(this, arguments);
      const duration = Date.now() - startTime;

      // Extract response headers
      const responseHeaders = {};
      response.headers.forEach((value, key) => {
        responseHeaders[key] = value;
      });

      const contentType = response.headers.get('content-type') || '';
      const requestAccept = requestHeaders['accept'] || '';
      const isEventStream = /text\/event-stream/i.test(contentType) || /text\/event-stream/i.test(requestAccept);

      // Capture response body
      let responseBody = null;
      let bodyBytes = 0;

      if (isEventStream && response.body) {
        // Handle streaming response
        const reader = response.body.getReader();
        const chunks = [];

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          chunks.push(value);
          bodyBytes += value.byteLength;
        }

        const capturedBuffer = Buffer.concat(chunks.map(c => Buffer.from(c)));
        responseBody = capturedBuffer.toString('utf8');

        // Log the complete stream
        log('FETCH_RESPONSE', {
          id: requestId,
          url: requestUrl,
          method: method,
          requestHeaders: requestHeaders,
          requestBody: requestBody,
          status: response.status,
          statusText: response.statusText,
          responseHeaders: responseHeaders,
          duration: `${duration}ms`,
          bodyBytes: bodyBytes,
          responseBody: responseBody
        });

        // Return a new response with the captured data
        const transformedStream = new ReadableStream({
          start(controller) {
            controller.enqueue(capturedBuffer);
            controller.close();
          }
        });

        return new Response(transformedStream, {
          status: response.status,
          statusText: response.statusText,
          headers: response.headers,
        });
      } else {
        // Handle non-streaming response
        const clone = response.clone();
        try {
          const arrayBuffer = await clone.arrayBuffer();
          bodyBytes = arrayBuffer.byteLength;

          const isTextLike = /^(text\/|application\/(json|xml|javascript))/i.test(contentType);
          if (isTextLike) {
            responseBody = Buffer.from(arrayBuffer).toString('utf8');
            try {
              responseBody = JSON.parse(responseBody);
            } catch (e) {
              // Keep as string if not JSON
            }
          } else {
            responseBody = `<${bodyBytes} bytes binary>`;
          }
        } catch (e) {
          responseBody = '[unable to read response body]';
        }

        // Log the response
        log('FETCH_RESPONSE', {
          id: requestId,
          url: requestUrl,
          method: method,
          requestHeaders: requestHeaders,
          requestBody: requestBody,
          status: response.status,
          statusText: response.statusText,
          responseHeaders: responseHeaders,
          duration: `${duration}ms`,
          bodyBytes: bodyBytes,
          responseBody: responseBody
        });

        return response;
      }
    } catch (error) {
      // Log error but don't break fetch
      try {
        log('FETCH_ERROR', {
          url: typeof url === 'string' ? url : url.url || url.href,
          message: error.message,
          stack: error.stack
        });
      } catch (logErr) {
        // Silent fail
      }
      throw error;
    }
  };
}

// Store original require
const originalRequire = Module.prototype.require;

// Intercept require calls
Module.prototype.require = function(id) {
  const module = originalRequire.apply(this, arguments);

  // Hook into http and https modules
  if (id === 'http' || id === 'https') {
    // Skip logging module load - not needed
    return instrumentHTTPModule(module, id);
  }

  return module;
};

// Instrument HTTP/HTTPS modules
function instrumentHTTPModule(httpModule, moduleName) {
  const originalRequest = httpModule.request;
  const originalGet = httpModule.get;

  // Wrap request method
  httpModule.request = function(...args) {
    const startTime = Date.now();

    // Parse request options
    let options = {};
    let callback;

    if (typeof args[0] === 'string') {
      options = { url: args[0] };
      callback = args[1];
    } else if (typeof args[0] === 'object') {
      options = args[0];
      callback = args[1];
    }

    const requestId = Math.random().toString(36).substring(7);

    // Build full URL
    const protocol = options.protocol || (moduleName === 'https' ? 'https:' : 'http:');
    const hostname = options.hostname || options.host || 'localhost';
    const port = options.port || (protocol === 'https:' ? 443 : 80);
    const path = options.path || '/';
    const fullUrl = options.url || `${protocol}//${hostname}${port !== 80 && port !== 443 ? ':' + port : ''}${path}`;

    // Ignore localhost and npm registry requests
    if (hostname === 'localhost' ||
        hostname === '127.0.0.1' ||
        hostname.startsWith('localhost:') ||
        hostname.startsWith('127.0.0.1:') ||
        hostname.includes('registry.npmjs.org') ||
        hostname.includes('registry.yarnpkg.com') ||
        hostname.includes('npm.pkg.github.com')) {
      return originalRequest.apply(this, args);
    }

    // Capture request body
    const requestChunks = [];

    // Call original request
    const request = originalRequest.apply(this, args);

    // Intercept request.write to capture body
    const originalWrite = request.write.bind(request);
    request.write = function(chunk, encoding, callback) {
      if (chunk) {
        requestChunks.push(Buffer.from(chunk));
      }
      return originalWrite(chunk, encoding, callback);
    };

    // Intercept request.end to finalize request logging
    const originalEnd = request.end.bind(request);
    request.end = function(chunk, encoding, callback) {
      if (chunk) {
        requestChunks.push(Buffer.from(chunk));
      }

      // Combine all request chunks
      let requestBody = null;
      if (requestChunks.length > 0) {
        requestBody = Buffer.concat(requestChunks).toString('utf8');
        try {
          requestBody = JSON.parse(requestBody);
        } catch (e) {
          // Keep as string if not JSON
        }
      }

      // Store for response logging
      request.__requestBody = requestBody;
      request.__requestId = requestId;
      request.__requestUrl = fullUrl;
      request.__requestMethod = options.method || 'GET';
      request.__requestHeaders = options.headers;
      request.__startTime = startTime;

      return originalEnd(chunk, encoding, callback);
    };

    // Intercept callback to capture response
    const wrappedCallback = function(response) {
      const duration = Date.now() - startTime;

      // Accumulate all response chunks
      const responseChunks = [];
      const originalOn = response.on.bind(response);

      response.on = function(event, listener) {
        if (event === 'data') {
          return originalOn(event, function(chunk) {
            responseChunks.push(Buffer.from(chunk));
            return listener.apply(this, arguments);
          });
        }

        if (event === 'end') {
          return originalOn(event, function() {
            // Combine all chunks into final response body
            let responseBody = Buffer.concat(responseChunks).toString('utf8');

            // Try to parse as JSON
            try {
              responseBody = JSON.parse(responseBody);
            } catch (e) {
              // Keep as string if not JSON
            }

            // Log final complete request and response
            log('HTTP_RESPONSE', {
              id: request.__requestId,
              url: request.__requestUrl,
              method: request.__requestMethod,
              requestHeaders: request.__requestHeaders,
              requestBody: request.__requestBody,
              status: response.statusCode,
              statusText: response.statusMessage,
              responseHeaders: response.headers,
              duration: `${duration}ms`,
              bodyLength: Buffer.concat(responseChunks).length,
              responseBody: responseBody
            });

            return listener.apply(this, arguments);
          });
        }

        return originalOn(event, listener);
      };

      if (callback) {
        return callback.apply(this, arguments);
      }
    };

    // Replace callback with wrapped version
    if (callback) {
      args[1] = wrappedCallback;
    }

    // Hook into request events for errors and no-callback case
    const originalRequestOn = request.on.bind(request);
    request.on = function(event, listener) {
      if (event === 'response' && !callback) {
        return originalRequestOn(event, function(response) {
          wrappedCallback(response);
          return listener.apply(this, arguments);
        });
      }

      if (event === 'error') {
        return originalRequestOn(event, function(error) {
          log('HTTP_ERROR', {
            id: request.__requestId,
            url: request.__requestUrl,
            message: error.message,
            code: error.code,
            stack: error.stack
          });
          return listener.apply(this, arguments);
        });
      }

      return originalRequestOn(event, listener);
    };

    return request;
  };

  // Wrap get method (convenience wrapper for request)
  httpModule.get = function(...args) {
    if (typeof args[0] === 'object') {
      args[0].method = 'GET';
    }
    return httpModule.request.apply(this, args);
  };

  return httpModule;
}

// Cleanup on exit
process.on('exit', () => {
  // Skip logging unload - not needed
  try {
    logStream.end();
  } catch (err) {
    // Ignore
  }
});

module.exports = {
  log,
  LOG_FILE
};
