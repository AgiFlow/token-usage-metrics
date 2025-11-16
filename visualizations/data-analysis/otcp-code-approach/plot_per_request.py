
import matplotlib.pyplot as plt
import numpy as np
import json

# Session data
sessions = [
  {
    "name": "session-1",
    "calls": [
      {
        "timestamp": "2025-11-16T08:14:50.793Z",
        "inputTokens": 1649,
        "outputTokens": 808,
        "totalTokens": 2457,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:14:53.095Z",
        "inputTokens": 17608,
        "outputTokens": 649,
        "totalTokens": 18257,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:15:10.231Z",
        "inputTokens": 20556,
        "outputTokens": 512,
        "totalTokens": 21068,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:16:47.967Z",
        "inputTokens": 22649,
        "outputTokens": 119,
        "totalTokens": 22768,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:16:55.489Z",
        "inputTokens": 22838,
        "outputTokens": 107,
        "totalTokens": 22945,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:17:01.549Z",
        "inputTokens": 23622,
        "outputTokens": 127,
        "totalTokens": 23749,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:17:38.789Z",
        "inputTokens": 25145,
        "outputTokens": 102,
        "totalTokens": 25247,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:18:12.617Z",
        "inputTokens": 25937,
        "outputTokens": 506,
        "totalTokens": 26443,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:18:23.084Z",
        "inputTokens": 26688,
        "outputTokens": 491,
        "totalTokens": 27179,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-2",
    "calls": [
      {
        "timestamp": "2025-11-16T08:19:49.988Z",
        "inputTokens": 16846,
        "outputTokens": 415,
        "totalTokens": 17261,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:19:53.113Z",
        "inputTokens": 17224,
        "outputTokens": 89,
        "totalTokens": 17313,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:19:57.214Z",
        "inputTokens": 1649,
        "outputTokens": 1081,
        "totalTokens": 2730,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:20:24.461Z",
        "inputTokens": 20003,
        "outputTokens": 130,
        "totalTokens": 20133,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:21:08.109Z",
        "inputTokens": 22074,
        "outputTokens": 1782,
        "totalTokens": 23856,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:21:18.911Z",
        "inputTokens": 24437,
        "outputTokens": 91,
        "totalTokens": 24528,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:21:22.105Z",
        "inputTokens": 24626,
        "outputTokens": 90,
        "totalTokens": 24716,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:22:07.402Z",
        "inputTokens": 25243,
        "outputTokens": 130,
        "totalTokens": 25373,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:22:13.806Z",
        "inputTokens": 26369,
        "outputTokens": 98,
        "totalTokens": 26467,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      }
    ]
  },
  {
    "name": "session-3",
    "calls": [
      {
        "timestamp": "2025-11-16T08:24:23.400Z",
        "inputTokens": 17638,
        "outputTokens": 435,
        "totalTokens": 18073,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:24:33.730Z",
        "inputTokens": 1649,
        "outputTokens": 1319,
        "totalTokens": 2968,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:25:47.651Z",
        "inputTokens": 20427,
        "outputTokens": 375,
        "totalTokens": 20802,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:06.692Z",
        "inputTokens": 20899,
        "outputTokens": 1541,
        "totalTokens": 22440,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:10.296Z",
        "inputTokens": 22485,
        "outputTokens": 106,
        "totalTokens": 22591,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:13.840Z",
        "inputTokens": 22634,
        "outputTokens": 97,
        "totalTokens": 22731,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:17.169Z",
        "inputTokens": 25099,
        "outputTokens": 101,
        "totalTokens": 25200,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:20.812Z",
        "inputTokens": 25298,
        "outputTokens": 108,
        "totalTokens": 25406,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:24.025Z",
        "inputTokens": 25651,
        "outputTokens": 110,
        "totalTokens": 25761,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:35.432Z",
        "inputTokens": 26169,
        "outputTokens": 129,
        "totalTokens": 26298,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:26:40.229Z",
        "inputTokens": 27162,
        "outputTokens": 110,
        "totalTokens": 27272,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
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
fig.suptitle(f'data-analysis - otcp-code-approach\nToken Usage Across Sessions',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/otcp-code-approach/token_usage_per_request.png', dpi=300, bbox_inches='tight')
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
