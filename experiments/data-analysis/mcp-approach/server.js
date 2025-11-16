#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Set up Python virtual environment path
const venvPython = path.join(__dirname, 'venv', 'bin', 'python3');
process.env.VIRTUAL_ENV = path.join(__dirname, 'venv');
process.env.PATH = `${path.join(__dirname, 'venv', 'bin')}:${process.env.PATH}`;

// MCP Server for Data Analysis and Visualization
const server = new Server(
  {
    name: "data-analysis-server",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// Tool: Read CSV Data
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "analyze_data",
        description: "Analyze CSV data and compute statistics including averages by department, top performers, correlations, and distributions.",
        inputSchema: {
          type: "object",
          properties: {
            data: {
              type: "array",
              description: "Array of data objects to analyze",
            },
            analysis_type: {
              type: "string",
              enum: ["summary", "department_stats", "correlation", "distribution"],
              description: "Type of analysis to perform",
            },
            group_by: {
              type: "string",
              description: "Field to group by (e.g., 'department', 'location')",
            },
            metrics: {
              type: "array",
              description: "Metrics to calculate (e.g., ['salary', 'performance_score'])",
              items: {
                type: "string"
              }
            }
          },
          required: ["data", "analysis_type"],
        },
      },
      {
        name: "create_visualization",
        description: "Create a data visualization chart and save it as PNG. Supports bar charts, scatter plots, and pie charts.",
        inputSchema: {
          type: "object",
          properties: {
            chart_type: {
              type: "string",
              enum: ["bar", "scatter", "pie", "line"],
              description: "Type of chart to create",
            },
            data: {
              type: "object",
              description: "Data for the chart (format depends on chart_type)",
            },
            title: {
              type: "string",
              description: "Chart title",
            },
            x_label: {
              type: "string",
              description: "X-axis label (for bar/scatter/line charts)",
            },
            y_label: {
              type: "string",
              description: "Y-axis label (for bar/scatter/line charts)",
            },
            output_file: {
              type: "string",
              description: "Output filename (will be saved in output/ directory)",
            },
          },
          required: ["chart_type", "data", "title", "output_file"],
        },
      },
    ],
  };
});

// Helper function to parse CSV
function parseCSV(csvContent) {
  const lines = csvContent.trim().split('\n');
  const headers = lines[0].split(',').map(h => h.trim());

  return lines.slice(1).map(line => {
    const values = line.split(',').map(v => v.trim());
    const obj = {};

    headers.forEach((header, index) => {
      const value = values[index];
      // Try to convert to number if possible
      obj[header] = isNaN(value) ? value : parseFloat(value);
    });

    return obj;
  });
}

// Helper function to calculate statistics
function calculateStats(data, groupBy, metrics) {
  const groups = {};

  data.forEach(row => {
    const key = row[groupBy];
    if (!groups[key]) {
      groups[key] = { values: {}, count: 0 };
      metrics.forEach(metric => {
        groups[key].values[metric] = [];
      });
    }

    metrics.forEach(metric => {
      if (typeof row[metric] === 'number') {
        groups[key].values[metric].push(row[metric]);
      }
    });
    groups[key].count++;
  });

  const results = {};
  Object.keys(groups).forEach(key => {
    results[key] = { count: groups[key].count };
    metrics.forEach(metric => {
      const values = groups[key].values[metric];
      if (values.length > 0) {
        const sum = values.reduce((a, b) => a + b, 0);
        results[key][`avg_${metric}`] = Math.round((sum / values.length) * 100) / 100;
      }
    });
  });

  return results;
}

// Helper function to calculate correlation
function calculateCorrelation(data, field1, field2) {
  const values1 = data.map(d => d[field1]).filter(v => typeof v === 'number');
  const values2 = data.map(d => d[field2]).filter(v => typeof v === 'number');

  const n = Math.min(values1.length, values2.length);
  const mean1 = values1.reduce((a, b) => a + b, 0) / n;
  const mean2 = values2.reduce((a, b) => a + b, 0) / n;

  let numerator = 0;
  let denominator1 = 0;
  let denominator2 = 0;

  for (let i = 0; i < n; i++) {
    const diff1 = values1[i] - mean1;
    const diff2 = values2[i] - mean2;
    numerator += diff1 * diff2;
    denominator1 += diff1 * diff1;
    denominator2 += diff2 * diff2;
  }

  const correlation = numerator / Math.sqrt(denominator1 * denominator2);
  return Math.round(correlation * 1000) / 1000;
}

// Helper function to create visualization using Python
async function createVisualization(chartType, data, title, xLabel, yLabel, outputFile) {
  const outputDir = path.join(__dirname, 'output');
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  const outputPath = path.join(outputDir, outputFile);

  // Create Python script for visualization
  let pythonScript = `
import matplotlib.pyplot as plt
import seaborn as sns
import json
import sys

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

data = json.loads('''${JSON.stringify(data)}''')
`;

  if (chartType === 'bar') {
    pythonScript += `
labels = list(data.keys())
values = list(data.values())

bars = plt.bar(labels, values, color='steelblue', alpha=0.8)
plt.title('${title}', fontsize=16, fontweight='bold')
plt.xlabel('${xLabel}', fontsize=12)
plt.ylabel('${yLabel}', fontsize=12)
plt.xticks(rotation=45, ha='right')

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.2f}' if height < 1000 else f'{height:,.0f}',
             ha='center', va='bottom', fontsize=10)
`;
  } else if (chartType === 'scatter') {
    pythonScript += `
x = data['x']
y = data['y']
plt.scatter(x, y, alpha=0.6, s=100, color='coral')

# Add trend line
import numpy as np
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
plt.plot(sorted(x), p(sorted(x)), "k--", alpha=0.5, linewidth=2)

plt.title('${title}', fontsize=16, fontweight='bold')
plt.xlabel('${xLabel}', fontsize=12)
plt.ylabel('${yLabel}', fontsize=12)
plt.grid(True, alpha=0.3)
`;
  } else if (chartType === 'pie') {
    pythonScript += `
labels = list(data.keys())
values = list(data.values())

colors = sns.color_palette('Set3', len(labels))
plt.pie(values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
plt.title('${title}', fontsize=16, fontweight='bold', pad=20)
plt.axis('equal')
`;
  }

  pythonScript += `
plt.tight_layout()
plt.savefig('${outputPath}', dpi=300, bbox_inches='tight')
print("Chart saved successfully")
`;

  // Write Python script to temp file
  const scriptPath = path.join(outputDir, 'temp_viz.py');
  fs.writeFileSync(scriptPath, pythonScript);

  try {
    // Execute Python script using venv
    const venvPython = path.join(__dirname, 'venv', 'bin', 'python3');
    const { stdout, stderr } = await execAsync(`"${venvPython}" "${scriptPath}"`);

    // Clean up temp script
    fs.unlinkSync(scriptPath);

    if (stderr && !stderr.includes('UserWarning')) {
      throw new Error(stderr);
    }

    return { success: true, output_path: outputPath, message: stdout };
  } catch (error) {
    // Clean up temp script on error
    if (fs.existsSync(scriptPath)) {
      fs.unlinkSync(scriptPath);
    }
    throw error;
  }
}

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    if (name === "analyze_data") {
      const { data, analysis_type, group_by, metrics } = args;
      let results = {};

      if (analysis_type === "department_stats" && group_by && metrics) {
        results = calculateStats(data, group_by, metrics);
      } else if (analysis_type === "correlation") {
        const corr = calculateCorrelation(data, metrics[0], metrics[1]);
        results = { correlation: corr, field1: metrics[0], field2: metrics[1] };
      } else if (analysis_type === "distribution" && group_by) {
        const dist = {};
        data.forEach(row => {
          const key = row[group_by];
          dist[key] = (dist[key] || 0) + 1;
        });
        results = dist;
      } else if (analysis_type === "summary") {
        // Get top performers
        const sorted = [...data].sort((a, b) => b.performance_score - a.performance_score);
        results.top_performers = sorted.slice(0, 3).map(p => ({
          name: p.name,
          score: p.performance_score
        }));
      }

      return {
        content: [
          {
            type: "text",
            text: JSON.stringify({ success: true, results }, null, 2),
          },
        ],
      };
    }

    if (name === "create_visualization") {
      const { chart_type, data, title, x_label, y_label, output_file } = args;

      const result = await createVisualization(
        chart_type,
        data,
        title,
        x_label || '',
        y_label || '',
        output_file
      );

      return {
        content: [
          {
            type: "text",
            text: JSON.stringify(result, null, 2),
          },
        ],
      };
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (error) {
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify({
            success: false,
            error: error.message
          }, null, 2),
        },
      ],
      isError: true,
    };
  }
});

// Start the server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("Data Analysis MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
