
import matplotlib.pyplot as plt
import numpy as np

# Approaches data
approaches = [
  {
    "name": "code-skill-approach",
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
    "name": "mcp-approach",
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
    "name": "mcp-approach-optimized",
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
    "name": "mcp-proxy-approach",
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
    "name": "otcp-code-approach",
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
fig.suptitle(f'data-analysis - session-1\nToken Usage Across Approaches',
             fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('/Users/vuongngo/workspace/tool-metrics/visualizations/data-analysis/approaches-comparison/session-1/token_usage_per_request.png', dpi=300, bbox_inches='tight')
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
