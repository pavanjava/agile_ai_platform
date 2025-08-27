# Agile AI Platform

An intelligent AI-powered platform that transforms agile initiatives and epics into user stories and test scenarios using multi-agent LLMs.

## Overview

This platform ingests agile planning data (initiatives & epics) from CSV or Excel files and automatically generates comprehensive user stories and test scenarios, which are then saved to Qdrant vector database for efficient retrieval and management.

## Architecture

```
CSV/Excel (Initiatives & Epics) → AI Platform → User Stories → Test Scenarios → Qdrant DB
```

## Project Structure

```
agile_ai_platform/
├── .idea/              # IDE configuration
├── .venv/              # Virtual environment
├── apis/               # API endpoints
├── data/               # Data files
│   └── Book1.xlsx      # Sample initiatives & epics data
├── gen_ai/             # AI generation modules
│   ├── __init__.py
│   ├── ageile_agents.py  # Multi-agent LLM logic
│   └── file_parser.py    # File parsing utilities
├── ui/                 # User interface
│   └── readme.md
├── architecture.png    # System architecture diagram
├── LICENSE
├── README.md
└── requirements.txt    # Python dependencies
```

## Features

- **Multi-format Input**: Supports CSV and Excel file formats
- **AI-Powered Generation**: Uses multi-agent LLMs to generate user stories and test scenarios
- **Vector Database Integration**: Stores generated content in Qdrant for efficient search and retrieval
- **Scalable Architecture**: Modular design for easy extension and maintenance

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agile_ai_platform
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python gen_ai/file_parser.py
   ```

## Usage

1. Place your initiatives and epics data in CSV or Excel format in the `data/` directory
2. Run the file parser to extract and structure the data
3. The AI agents will generate user stories and test scenarios
4. Generated content is automatically saved to Qdrant database

## Requirements

- Python 3.13+
- Pandas for data processing
- AI/ML libraries for LLM integration
- Qdrant for vector database operations

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the terms specified in the LICENSE file.

# spin the prefect workflow server
-  `uvx prefect server start`