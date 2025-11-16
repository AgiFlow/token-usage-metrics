
import matplotlib.pyplot as plt
import numpy as np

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
ax.set_title(f'data-analysis - mcp-approach\nCumulative Token Usage Across Sessions',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/mcp-approach/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
