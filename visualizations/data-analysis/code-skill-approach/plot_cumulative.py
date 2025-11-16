
import matplotlib.pyplot as plt
import numpy as np

# Session data
sessions = [
  {
    "name": "session-1",
    "calls": [
      {
        "timestamp": "2025-11-16T08:00:24.398Z",
        "inputTokens": 1648,
        "outputTokens": 498,
        "totalTokens": 2146,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:00:24.509Z",
        "inputTokens": 16966,
        "outputTokens": 429,
        "totalTokens": 17395,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:00:53.015Z",
        "inputTokens": 19749,
        "outputTokens": 1794,
        "totalTokens": 21543,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:04.702Z",
        "inputTokens": 21847,
        "outputTokens": 88,
        "totalTokens": 21935,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:08.051Z",
        "inputTokens": 22343,
        "outputTokens": 109,
        "totalTokens": 22452,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:12.004Z",
        "inputTokens": 23248,
        "outputTokens": 109,
        "totalTokens": 23357,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:19.020Z",
        "inputTokens": 23770,
        "outputTokens": 346,
        "totalTokens": 24116,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:01:27.110Z",
        "inputTokens": 24361,
        "outputTokens": 444,
        "totalTokens": 24805,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-2",
    "calls": [
      {
        "timestamp": "2025-11-16T08:02:03.101Z",
        "inputTokens": 16966,
        "outputTokens": 420,
        "totalTokens": 17386,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:21.827Z",
        "inputTokens": 1648,
        "outputTokens": 2240,
        "totalTokens": 3888,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:02:29.057Z",
        "inputTokens": 19740,
        "outputTokens": 1801,
        "totalTokens": 21541,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:35.134Z",
        "inputTokens": 21697,
        "outputTokens": 99,
        "totalTokens": 21796,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:38.601Z",
        "inputTokens": 21893,
        "outputTokens": 89,
        "totalTokens": 21982,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:42.203Z",
        "inputTokens": 22598,
        "outputTokens": 109,
        "totalTokens": 22707,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:02:46.215Z",
        "inputTokens": 23290,
        "outputTokens": 112,
        "totalTokens": 23402,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      }
    ]
  },
  {
    "name": "session-3",
    "calls": [
      {
        "timestamp": "2025-11-16T08:03:30.630Z",
        "inputTokens": 16966,
        "outputTokens": 420,
        "totalTokens": 17386,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:03:35.963Z",
        "inputTokens": 1648,
        "outputTokens": 991,
        "totalTokens": 2639,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T08:03:42.626Z",
        "inputTokens": 19740,
        "outputTokens": 336,
        "totalTokens": 20076,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:04:16.852Z",
        "inputTokens": 22057,
        "outputTokens": 90,
        "totalTokens": 22147,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:04:19.936Z",
        "inputTokens": 22555,
        "outputTokens": 109,
        "totalTokens": 22664,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T08:04:25.850Z",
        "inputTokens": 23551,
        "outputTokens": 103,
        "totalTokens": 23654,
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
ax.set_title(f'data-analysis - code-skill-approach\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/code-skill-approach/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
