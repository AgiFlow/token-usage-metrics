
import matplotlib.pyplot as plt
import numpy as np
import json

# Session data
sessions = [
  {
    "name": "session-1",
    "calls": [
      {
        "timestamp": "2025-11-16T08:10:20.863Z",
        "inputTokens": 1625,
        "outputTokens": 935,
        "totalTokens": 2560,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:10:21.848Z",
        "inputTokens": 17321,
        "outputTokens": 370,
        "totalTokens": 17691,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:10:31.377Z",
        "inputTokens": 20088,
        "outputTokens": 105,
        "totalTokens": 20193,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:10:37.400Z",
        "inputTokens": 21057,
        "outputTokens": 284,
        "totalTokens": 21341,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:10:43.511Z",
        "inputTokens": 21383,
        "outputTokens": 414,
        "totalTokens": 21797,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:10:47.646Z",
        "inputTokens": 22352,
        "outputTokens": 126,
        "totalTokens": 22478,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:10:56.457Z",
        "inputTokens": 22759,
        "outputTokens": 283,
        "totalTokens": 23042,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:11:39.380Z",
        "inputTokens": 25215,
        "outputTokens": 417,
        "totalTokens": 25632,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-2",
    "calls": [
      {
        "timestamp": "2025-11-16T08:13:07.513Z",
        "inputTokens": 17321,
        "outputTokens": 428,
        "totalTokens": 17749,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:13:08.239Z",
        "inputTokens": 1625,
        "outputTokens": 895,
        "totalTokens": 2520,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:13:15.041Z",
        "inputTokens": 18633,
        "outputTokens": 387,
        "totalTokens": 19020,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:13:24.627Z",
        "inputTokens": 19749,
        "outputTokens": 804,
        "totalTokens": 20553,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:13:40.539Z",
        "inputTokens": 21316,
        "outputTokens": 370,
        "totalTokens": 21686,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-3",
    "calls": [
      {
        "timestamp": "2025-11-16T08:14:01.463Z",
        "inputTokens": 17321,
        "outputTokens": 407,
        "totalTokens": 17728,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:14:05.080Z",
        "inputTokens": 1625,
        "outputTokens": 963,
        "totalTokens": 2588,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:14:08.813Z",
        "inputTokens": 18612,
        "outputTokens": 368,
        "totalTokens": 18980,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:14:18.780Z",
        "inputTokens": 19709,
        "outputTokens": 789,
        "totalTokens": 20498,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:14:35.383Z",
        "inputTokens": 21240,
        "outputTokens": 381,
        "totalTokens": 21621,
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
fig.suptitle(f'data-analysis - mcp-proxy-approach\nToken Usage Across Sessions',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/mcp-proxy-approach/token_usage_per_request.png', dpi=300, bbox_inches='tight')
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
