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

// MCP Server for Data Analysis and Visualization (Optimized)
const server = new Server(
  {
    name: "data-analysis-server-optimized",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// Tool definitions - optimized to use file paths instead of passing data
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "analyze_csv_file",
        description: "Analyze CSV file and compute statistics. Pass file path instead of data to reduce token usage. Returns computed statistics.",
        inputSchema: {
          type: "object",
          properties: {
            file_path: {
              type: "string",
              description: "Path to the CSV file (relative to shared directory)",
            },
            analysis_type: {
              type: "string",
              enum: ["summary", "department_stats", "correlation", "distribution", "all"],
              description: "Type of analysis to perform. Use 'all' to get all analyses in one call.",
            },
            group_by: {
              type: "string",
              description: "Field to group by (e.g., 'department', 'location') - required for department_stats and distribution",
            },
            metrics: {
              type: "array",
              description: "Metrics to calculate (e.g., ['salary', 'performance_score']) - required for department_stats and correlation",
              items: {
                type: "string"
              }
            }
          },
          required: ["file_path", "analysis_type"],
        },
      },
      {
        name: "create_visualization_from_file",
        description: "Create a visualization directly from CSV file. Pass file path and chart configuration to avoid sending data.",
        inputSchema: {
          type: "object",
          properties: {
            file_path: {
              type: "string",
              description: "Path to the CSV file (relative to shared directory)",
            },
            chart_type: {
              type: "string",
              enum: ["bar_avg_by_group", "scatter_correlation", "pie_distribution"],
              description: "Type of chart: bar_avg_by_group (averages), scatter_correlation (x vs y), pie_distribution (counts)",
            },
            group_by: {
              type: "string",
              description: "Field to group by (for bar charts and pie charts)",
            },
            metric: {
              type: "string",
              description: "Metric to calculate average for (for bar charts, e.g., 'salary', 'performance_score')",
            },
            x_field: {
              type: "string",
              description: "X-axis field (for scatter plots, e.g., 'years_experience')",
            },
            y_field: {
              type: "string",
              description: "Y-axis field (for scatter plots, e.g., 'salary')",
            },
            title: {
              type: "string",
              description: "Chart title",
            },
            output_file: {
              type: "string",
              description: "Output filename (will be saved in output/ directory)",
            },
          },
          required: ["file_path", "chart_type", "title", "output_file"],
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
async function createVisualizationFromFile(filePath, chartType, config, title, outputFile) {
  const outputDir = path.join(__dirname, 'output');
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  const outputPath = path.join(outputDir, outputFile);

  // Create Python script for visualization
  let pythonScript = `
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Read CSV
df = pd.read_csv('${filePath}')
`;

  if (chartType === 'bar_avg_by_group') {
    const { group_by, metric } = config;
    pythonScript += `
# Calculate averages
grouped = df.groupby('${group_by}')['${metric}'].mean().sort_values(ascending=False)

bars = plt.bar(grouped.index, grouped.values, color='steelblue', alpha=0.8)
plt.title('${title}', fontsize=16, fontweight='bold')
plt.xlabel('${group_by}', fontsize=12)
plt.ylabel('Average ${metric}', fontsize=12)
plt.xticks(rotation=45, ha='right')

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.2f}' if height < 1000 else f'{height:,.0f}',
             ha='center', va='bottom', fontsize=10)
`;
  } else if (chartType === 'scatter_correlation') {
    const { x_field, y_field } = config;
    pythonScript += `
x = df['${x_field}']
y = df['${y_field}']

plt.scatter(x, y, alpha=0.6, s=100, color='coral')

# Add trend line
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
plt.plot(sorted(x), p(sorted(x)), "k--", alpha=0.5, linewidth=2)

# Calculate correlation
correlation = df['${x_field}'].corr(df['${y_field}'])

plt.title('${title} (r={:.3f})'.format(correlation), fontsize=16, fontweight='bold')
plt.xlabel('${x_field}', fontsize=12)
plt.ylabel('${y_field}', fontsize=12)
plt.grid(True, alpha=0.3)
`;
  } else if (chartType === 'pie_distribution') {
    const { group_by } = config;
    pythonScript += `
counts = df['${group_by}'].value_counts()
colors = sns.color_palette('Set3', len(counts))

plt.pie(counts.values, labels=counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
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
    if (name === "analyze_csv_file") {
      const { file_path, analysis_type, group_by, metrics } = args;
      const filePath = path.join(__dirname, '..', 'shared', file_path);

      if (!fs.existsSync(filePath)) {
        throw new Error(`File not found: ${filePath}`);
      }

      const csvContent = fs.readFileSync(filePath, 'utf-8');
      const data = parseCSV(csvContent);

      let results = {};

      if (analysis_type === "all") {
        // Return all analyses in one response
        results.department_stats_salary = calculateStats(data, 'department', ['salary']);
        results.department_stats_performance = calculateStats(data, 'department', ['performance_score']);
        results.correlation_experience_salary = {
          correlation: calculateCorrelation(data, 'years_experience', 'salary')
        };
        results.location_distribution = {};
        data.forEach(row => {
          const key = row['location'];
          results.location_distribution[key] = (results.location_distribution[key] || 0) + 1;
        });
        const sorted = [...data].sort((a, b) => b.performance_score - a.performance_score);
        results.top_performers = sorted.slice(0, 3).map(p => ({
          name: p.name,
          score: p.performance_score
        }));
      } else if (analysis_type === "department_stats" && group_by && metrics) {
        results = calculateStats(data, group_by, metrics);
      } else if (analysis_type === "correlation" && metrics && metrics.length >= 2) {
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

    if (name === "create_visualization_from_file") {
      const { file_path, chart_type, title, output_file, group_by, metric, x_field, y_field } = args;
      const filePath = path.join(__dirname, '..', 'shared', file_path);

      if (!fs.existsSync(filePath)) {
        throw new Error(`File not found: ${filePath}`);
      }

      const config = { group_by, metric, x_field, y_field };
      const result = await createVisualizationFromFile(filePath, chart_type, config, title, output_file);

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
  console.error("Data Analysis MCP Server (Optimized) running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
