# AI Research Agent & Whitepaper Generator

An AI-powered research agent that autonomously searches the web, gathers source-backed information, and generates structured, exportable whitepapers.

## Features

* 🔎 **Autonomous Web Research** — searches the web for relevant information using Tavily.
* 🤖 **AI Agent Workflow** — uses Claude with tool calling to perform iterative research.
* 📚 **Source-Backed Research** — collects supporting sources for researched information.
* 📝 **Whitepaper Generation** — organizes research into structured sections.
* 📄 **DOCX Export** — generates an exportable Word document.
* 🛡️ **Error Handling** — handles missing input and research/API errors.

## Architecture

```text
Topic Brief
     ↓
Research Agent
     ↓
Claude
     ↓
Web Search Tool
     ↓
Tavily
     ↓
Research Results
     ↓
Whitepaper Structure
     ↓
DOCX Export
```

## Project Structure

```text
ai-research-agent/
│
├── main.py              # Application entry point
├── agent.py             # AI research agent and tool-calling loop
├── tools.py             # Tavily web-search tool
├── requirements.txt     # Python dependencies
├── .env                 # API keys (not committed)
├── .gitignore           # Ignored files
└── README.md
```

## Technologies

* **Python**
* **Anthropic Claude**
* **Tavily**
* **Python-dotenv**
* **python-docx**

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-research-agent.git
cd ai-research-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file:

```env
ANTHROPIC_API_KEY=your_anthropic_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Never commit your `.env` file or API keys to GitHub.**

### 5. Run the application

```bash
python main.py
```

Enter a research topic when prompted:

```text
Enter your whitepaper topic brief:
The impact of generative AI on software development
```

The agent will perform web research and generate:

```text
research_whitepaper.docx
```

## Example Workflow

The agent performs iterative web research using tool calling,
analyzes the collected information, and generates a structured
whitepaper.

```text
User provides topic
        ↓
Agent analyzes research requirements
        ↓
Agent calls web_search
        ↓
Tavily returns search results
        ↓
Claude analyzes the results
        ↓
Agent performs additional searches if needed
        ↓
Research is organized
        ↓
Whitepaper is generated
        ↓
research_whitepaper.docx
```

## Environment Variables

| Variable            | Purpose                              |
| ------------------- | ------------------------------------ |
| `ANTHROPIC_API_KEY` | Authentication for Claude            |
| `TAVILY_API_KEY`    | Authentication for Tavily web search |

## Future Improvements

* Add actual supporting images to the generated whitepaper
* Add PDF export
* Improve source verification
* Add a web-based user interface
* Add research history and document storage
* Add customizable whitepaper templates

## License

This project is intended for educational and portfolio purposes.
