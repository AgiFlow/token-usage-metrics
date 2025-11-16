
import matplotlib.pyplot as plt
import numpy as np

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
ax.set_title(f'data-analysis - otcp-code-approach\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/otcp-code-approach/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
