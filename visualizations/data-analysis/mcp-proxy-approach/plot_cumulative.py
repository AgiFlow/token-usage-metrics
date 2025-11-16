
import matplotlib.pyplot as plt
import numpy as np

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
ax.set_title(f'data-analysis - mcp-proxy-approach\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/mcp-proxy-approach/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
