# 🌊🔍 Lenses MCP Server & AI Agents 🔎🌊

A comprehensive Model Context Protocol (MCP) server for [Lenses.io](https://lenses.io/) with integrated AI agents for real-time data analysis and fraud detection. This project provides seamless integration between Lenses (a self-service DataOps tool for Apache Kafka) and AI agents for intelligent data processing.

## 🚀 Features

- **MCP Server**: Full Model Context Protocol implementation for Lenses.io
- **AI Agents**: Multiple specialized agents for data analysis and fraud detection
- **Real-time Processing**: Live Kafka data consumption and analysis
- **Fraud Detection**: Multi-agent fraud detection system with risk scoring
- **SQL Integration**: Direct SQL querying of Kafka topics through Lenses
- **WebSocket Support**: Real-time data streaming capabilities

## 📋 Table of Contents

- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [AI Agents](#ai-agents)
- [Fraud Detection System](#fraud-detection-system)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [License](#license)

## 🛠️ Installation

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) for dependency management
- Lenses.io instance (Community Edition or Enterprise)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/VijayGottipati/-kafka-ai-agents.git
   cd lenses-mcp
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your Lenses configuration
   ```

4. **Run the MCP server**
   ```bash
   uv run src/lenses_mcp/server.py
   ```

## ⚙️ Configuration

Create a `.env` file with the following variables:

```env
# Lenses Configuration
LENSES_API_KEY=your_lenses_api_key
LENSES_API_HTTP_URL=http://your-lenses-instance
LENSES_API_HTTP_PORT=8080
LENSES_API_WEBSOCKET_URL=ws://your-lenses-instance
LENSES_API_WEBSOCKET_PORT=8080

# OpenAI Configuration (for AI agents)
OPENAI_API_KEY=your_openai_api_key
```

### Getting Lenses API Key

1. Create an [IAM Service Account](https://docs.lenses.io/latest/user-guide/iam/service-accounts) in your Lenses instance
2. Generate an API key for the service account
3. Add the API key to your `.env` file

## 🚀 Usage

### MCP Server

#### Standard I/O Transport
```bash
uv run src/lenses_mcp/server.py
```

#### HTTP Transport
```bash
uv run fastmcp run src/lenses_mcp/server.py --transport=http --port=8000
```

#### Claude Desktop Configuration
```json
{
  "mcpServers": {
    "Lenses.io": {
      "command": "uv",
      "args": [
        "run",
        "--project", "/path/to/lenses-mcp",
        "--with", "fastmcp",
        "fastmcp",
        "run",
        "/path/to/lenses-mcp/src/lenses_mcp/server.py"
      ],
      "env": {
        "LENSES_API_KEY": "your_lenses_api_key"
      },
      "transport": "stdio"
    }
  }
}
```

### AI Agents

#### Basic MCP Agent
```python
from ai_agent.mcp_agent import MCPAgent

agent = MCPAgent(
    openai_api_key="your_openai_key",
    lenses_base_url="ws://your-lenses-instance:8080",
    lenses_api_key="your_lenses_key"
)

# Query Kafka topics
result = agent.query_topics()
print(result)
```

#### Fraud Detection System
```python
from hackathon.run_fraud_detection import main

# Run the complete fraud detection pipeline
main()
```

## 📁 Project Structure

```
lenses-mcp/
├── src/lenses_mcp/              # Core MCP server
│   ├── clients/                 # HTTP and WebSocket clients
│   ├── tools/                   # MCP tool implementations
│   ├── config.py               # Configuration management
│   └── server.py               # Main MCP server
├── ai_agent/                    # AI agent implementations
│   ├── mcp_agent.py            # Main MCP agent
│   ├── mcp_agent_simple.py     # Simplified agent
│   └── example_usage.py        # Usage examples
├── fraud_detection_ai_agents/   # Fraud detection agents
│   ├── agent_coordinator.py    # Multi-agent coordinator
│   ├── anomaly_detection_agent.py
│   ├── data_analysis_agent.py
│   └── llm_narrative_agent.py
├── hackathon/                   # Hackathon project
│   └── fraud_detection/        # Complete fraud detection system
├── pyproject.toml              # Project configuration
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🤖 AI Agents

### MCP Agent
The main AI agent that uses OpenAI's function calling to intelligently interact with Lenses through MCP tools.

**Features:**
- Automatic tool selection based on user queries
- Real-time Kafka topic analysis
- SQL query generation and execution
- WebSocket data streaming

### Fraud Detection Agents

#### Agent Coordinator
Orchestrates multiple specialized agents for comprehensive fraud analysis.

#### Data Analysis Agent
Analyzes transaction patterns and identifies suspicious activities.

#### Anomaly Detection Agent
Uses machine learning to detect unusual patterns in real-time data.

#### LLM Narrative Agent
Generates human-readable reports and explanations of detected fraud patterns.

## 🚨 Fraud Detection System

A comprehensive multi-agent fraud detection system that processes credit card and PayPal transactions in real-time.

### Features
- **Real-time Processing**: Live Kafka data consumption
- **Multi-agent Analysis**: Coordinated analysis across specialized agents
- **Risk Scoring**: 1-10 risk score for each transaction
- **Pattern Recognition**: Identifies common fraud patterns
- **Evidence Collection**: Gathers supporting evidence for alerts
- **Recommendations**: Provides actionable recommendations

### Usage
```bash
# Run the complete fraud detection pipeline
uv run hackathon/run_fraud_detection.py

# Or run individual components
uv run hackathon/fraud_detection/runner.py
```

## 🔧 API Reference

### MCP Tools

#### Environments
- `list_environments()` - List available Lenses environments
- `get_environment(env_id)` - Get environment details

#### Topics
- `list_topics(env_id)` - List Kafka topics in an environment
- `get_topic_info(env_id, topic_name)` - Get topic details
- `get_topic_schema(env_id, topic_name)` - Get topic schema

#### SQL
- `execute_sql(env_id, query)` - Execute SQL queries on Kafka topics
- `get_sql_tables(env_id)` - List available SQL tables

#### Consumer Groups
- `list_consumer_groups(env_id)` - List Kafka consumer groups
- `get_consumer_group_info(env_id, group_id)` - Get consumer group details

## 🧪 Testing

```bash
# Test Lenses connection
uv run hackathon/test_lenses_connection.py

# Test MCP agent
uv run ai_agent/test_agent.py

# Run fraud detection with sample data
uv run hackathon/generate_sample_data.py
uv run hackathon/run_fraud_detection.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Lenses.io](https://lenses.io/) for the amazing DataOps platform
- [FastMCP](https://github.com/jlowin/fastmcp) for the MCP framework
- [OpenAI](https://openai.com/) for AI capabilities
- The Apache Kafka community for real-time streaming

## 📞 Support

- 📧 Email: support@your-domain.com
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/lenses-mcp/issues)
- 📖 Documentation: [Lenses.io Docs](https://docs.lenses.io/)

---

**Made with ❤️ for the real-time data community**
