
import matplotlib.pyplot as plt
import numpy as np

# Session data
sessions = [
  {
    "name": "session-1",
    "calls": [
      {
        "timestamp": "2025-11-16T07:55:22.973Z",
        "inputTokens": 17408,
        "outputTokens": 438,
        "totalTokens": 17846,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:55:25.972Z",
        "inputTokens": 1614,
        "outputTokens": 926,
        "totalTokens": 2540,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T07:55:33.198Z",
        "inputTokens": 18528,
        "outputTokens": 889,
        "totalTokens": 19417,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:55:48.978Z",
        "inputTokens": 20164,
        "outputTokens": 340,
        "totalTokens": 20504,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-2",
    "calls": [
      {
        "timestamp": "2025-11-16T07:58:52.002Z",
        "inputTokens": 1614,
        "outputTokens": 907,
        "totalTokens": 2521,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T07:58:52.550Z",
        "inputTokens": 17408,
        "outputTokens": 385,
        "totalTokens": 17793,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:59:02.347Z",
        "inputTokens": 18475,
        "outputTokens": 878,
        "totalTokens": 19353,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:59:18.686Z",
        "inputTokens": 20102,
        "outputTokens": 375,
        "totalTokens": 20477,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      }
    ]
  },
  {
    "name": "session-3",
    "calls": [
      {
        "timestamp": "2025-11-16T07:57:57.749Z",
        "inputTokens": 17408,
        "outputTokens": 384,
        "totalTokens": 17792,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:58:03.904Z",
        "inputTokens": 1614,
        "outputTokens": 1059,
        "totalTokens": 2673,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
      },
      {
        "timestamp": "2025-11-16T07:58:12.447Z",
        "inputTokens": 18474,
        "outputTokens": 1196,
        "totalTokens": 19670,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "tool_use"
      },
      {
        "timestamp": "2025-11-16T07:58:27.112Z",
        "inputTokens": 20419,
        "outputTokens": 254,
        "totalTokens": 20673,
        "model": "claude-sonnet-4-5-20250929",
        "stopReason": "end_turn"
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
ax.set_title(f'data-analysis - mcp-approach-optimized\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/mcp-approach-optimized/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
