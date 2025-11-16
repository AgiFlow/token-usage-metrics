
import matplotlib.pyplot as plt
import numpy as np

# Approaches data
approaches = [
  {
    "name": "code-skill-approach",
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
    "name": "mcp-approach",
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
    "name": "mcp-approach-optimized",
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
    "name": "mcp-proxy-approach",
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
    "name": "otcp-code-approach",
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
  }
]

# Set up the plot style
plt.style.use('seaborn-v0_8-darkgrid')
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 12))

# Colors for different approaches
colors = plt.cm.tab10(np.linspace(0, 1, len(approaches)))

# Plot 1: Total Input Tokens per Request (includes cache)
for idx, approach in enumerate(approaches):
    approach_name = approach['name']
    input_tokens = [call['inputTokens'] for call in approach['calls']]
    request_numbers = list(range(1, len(input_tokens) + 1))

    ax1.plot(request_numbers, input_tokens, marker='o', label=approach_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax1.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax1.set_ylabel('Input Tokens', fontsize=12, fontweight='bold')
ax1.set_title('Total Input Tokens per API Request\n(includes cache creation & cache read)',
              fontsize=14, fontweight='bold', pad=20)
ax1.legend(loc='best', fontsize=10)
ax1.grid(True, alpha=0.3)

# Plot 2: Output Tokens per Request
for idx, approach in enumerate(approaches):
    approach_name = approach['name']
    output_tokens = [call['outputTokens'] for call in approach['calls']]
    request_numbers = list(range(1, len(output_tokens) + 1))

    ax2.plot(request_numbers, output_tokens, marker='s', label=approach_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax2.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax2.set_ylabel('Output Tokens', fontsize=12, fontweight='bold')
ax2.set_title('Output Tokens per API Request', fontsize=14, fontweight='bold', pad=20)
ax2.legend(loc='best', fontsize=10)
ax2.grid(True, alpha=0.3)

# Plot 3: Total Tokens per Request
for idx, approach in enumerate(approaches):
    approach_name = approach['name']
    total_tokens = [call['totalTokens'] for call in approach['calls']]
    request_numbers = list(range(1, len(total_tokens) + 1))

    ax3.plot(request_numbers, total_tokens, marker='D', label=approach_name,
             color=colors[idx], linewidth=2, markersize=6, alpha=0.8)

ax3.set_xlabel('Request Number', fontsize=12, fontweight='bold')
ax3.set_ylabel('Total Tokens', fontsize=12, fontweight='bold')
ax3.set_title('Total Tokens per API Request\n(Total Input + Output)',
              fontsize=14, fontweight='bold', pad=20)
ax3.legend(loc='best', fontsize=10)
ax3.grid(True, alpha=0.3)

# Overall title
fig.suptitle(f'data-analysis - session-2\nToken Usage Across Approaches',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/approaches-comparison/session-2/token_usage_per_request.png', dpi=300, bbox_inches='tight')
print("✓ Saved: token_usage_per_request.png")

# Create summary statistics
print("\n" + "="*80)
print("SUMMARY STATISTICS")
print("="*80)

for approach in approaches:
    approach_name = approach['name']
    calls = approach['calls']

    total_input = sum(call['inputTokens'] for call in calls)
    total_output = sum(call['outputTokens'] for call in calls)
    total_tokens = sum(call['totalTokens'] for call in calls)

    avg_input = total_input / len(calls)
    avg_output = total_output / len(calls)
    avg_total = total_tokens / len(calls)

    print(f"\n{approach_name}:")
    print(f"  API Calls:        {len(calls)}")
    print(f"  Total Input:      {total_input:,} tokens (includes cache)")
    print(f"  Total Output:     {total_output:,} tokens")
    print(f"  Total Tokens:     {total_tokens:,} tokens")
    print(f"  Avg Input/Call:   {avg_input:.1f} tokens")
    print(f"  Avg Output/Call:  {avg_output:.1f} tokens")
    print(f"  Avg Total/Call:   {avg_total:.1f} tokens")

print("\n" + "="*80)
