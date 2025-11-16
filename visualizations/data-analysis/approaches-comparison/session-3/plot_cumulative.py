
import matplotlib.pyplot as plt
import numpy as np

# Approaches data
approaches = [
  {
    "name": "code-skill-approach",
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
  },
  {
    "name": "mcp-approach",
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
  },
  {
    "name": "mcp-approach-optimized",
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
  },
  {
    "name": "mcp-proxy-approach",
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
  },
  {
    "name": "otcp-code-approach",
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

# Colors for different approaches
colors = plt.cm.tab10(np.linspace(0, 1, len(approaches)))

# Plot cumulative tokens
for idx, approach in enumerate(approaches):
    approach_name = approach['name']
    total_tokens = [call['totalTokens'] for call in approach['calls']]

    # Calculate cumulative sum
    cumulative = np.cumsum(total_tokens)
    request_numbers = list(range(1, len(cumulative) + 1))

    ax.plot(request_numbers, cumulative, marker='o', label=approach_name,
            color=colors[idx], linewidth=2.5, markersize=7, alpha=0.8)

ax.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax.set_ylabel('Cumulative Tokens', fontsize=12, fontweight='bold')
ax.set_title(f'data-analysis - session-3\nCumulative Token Usage Across Approaches',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=11)
ax.grid(True, alpha=0.3)

# Format y-axis with thousands separator
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/approaches-comparison/session-3/cumulative_token_usage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cumulative_token_usage.png")
