
import matplotlib.pyplot as plt
import numpy as np
import json

# Session data
sessions = [
  {
    "name": "session-1",
    "calls": [
      {
        "timestamp": "2025-11-16T07:57:29.293Z",
        "inputTokens": 1624,
        "outputTokens": 503,
        "totalTokens": 2127,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T07:57:35.500Z",
        "inputTokens": 17261,
        "outputTokens": 578,
        "totalTokens": 17839,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:57:44.897Z",
        "inputTokens": 20149,
        "outputTokens": 366,
        "totalTokens": 20515,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:57:55.285Z",
        "inputTokens": 21139,
        "outputTokens": 78,
        "totalTokens": 21217,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:59:15.283Z",
        "inputTokens": 31316,
        "outputTokens": 7277,
        "totalTokens": 38593,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:00:59.453Z",
        "inputTokens": 36993,
        "outputTokens": 10597,
        "totalTokens": 47590,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:10.338Z",
        "inputTokens": 48040,
        "outputTokens": 582,
        "totalTokens": 48622,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:25.321Z",
        "inputTokens": 48779,
        "outputTokens": 620,
        "totalTokens": 49399,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:45.894Z",
        "inputTokens": 53597,
        "outputTokens": 409,
        "totalTokens": 54006,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-2",
    "calls": [
      {
        "timestamp": "2025-11-16T08:03:09.523Z",
        "inputTokens": 17283,
        "outputTokens": 588,
        "totalTokens": 17871,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:03:14.760Z",
        "inputTokens": 1624,
        "outputTokens": 840,
        "totalTokens": 2464,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:03:32.939Z",
        "inputTokens": 20181,
        "outputTokens": 314,
        "totalTokens": 20495,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:05:31.479Z",
        "inputTokens": 25071,
        "outputTokens": 11710,
        "totalTokens": 36781,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:05:44.663Z",
        "inputTokens": 41526,
        "outputTokens": 596,
        "totalTokens": 42122,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:06:51.915Z",
        "inputTokens": 42268,
        "outputTokens": 683,
        "totalTokens": 42951,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:06:56.173Z",
        "inputTokens": 43807,
        "outputTokens": 111,
        "totalTokens": 43918,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:07:02.976Z",
        "inputTokens": 48549,
        "outputTokens": 258,
        "totalTokens": 48807,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:07:58.577Z",
        "inputTokens": 53199,
        "outputTokens": 445,
        "totalTokens": 53644,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-3",
    "calls": [
      {
        "timestamp": "2025-11-16T08:08:25.469Z",
        "inputTokens": 1623,
        "outputTokens": 1108,
        "totalTokens": 2731,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:08:35.237Z",
        "inputTokens": 17282,
        "outputTokens": 563,
        "totalTokens": 17845,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:09:20.138Z",
        "inputTokens": 20155,
        "outputTokens": 379,
        "totalTokens": 20534,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:11:04.515Z",
        "inputTokens": 28418,
        "outputTokens": 4170,
        "totalTokens": 32588,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:12:20.080Z",
        "inputTokens": 39830,
        "outputTokens": 585,
        "totalTokens": 40415,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:13:14.286Z",
        "inputTokens": 41952,
        "outputTokens": 599,
        "totalTokens": 42551,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:14:08.559Z",
        "inputTokens": 47019,
        "outputTokens": 416,
        "totalTokens": 47435,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  }
]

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
ax1.set_title('Total Input Tokens per API Request\n(includes cache creation & cache read)',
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
ax3.set_title('Total Tokens per API Request\n(Total Input + Output)',
              fontsize=14, fontweight='bold', pad=20)
ax3.legend(loc='best', fontsize=10)
ax3.grid(True, alpha=0.3)

# Overall title
fig.suptitle(f'data-analysis - mcp-approach\nToken Usage Across Sessions',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/mcp-approach/token_usage_per_request.png', dpi=300, bbox_inches='tight')
print("✓ Saved: token_usage_per_request.png")

# Create summary statistics
print("\n" + "="*80)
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

    print(f"\n{session_name}:")
    print(f"  API Calls:        {len(calls)}")
    print(f"  Total Input:      {total_input:,} tokens (includes cache)")
    print(f"  Total Output:     {total_output:,} tokens")
    print(f"  Total Tokens:     {total_tokens:,} tokens")
    print(f"  Avg Input/Call:   {avg_input:.1f} tokens")
    print(f"  Avg Output/Call:  {avg_output:.1f} tokens")
    print(f"  Avg Total/Call:   {avg_total:.1f} tokens")

print("\n" + "="*80)
