# Sanskrit RAG System

A sophisticated Question-Answering system designed specifically for Sanskrit documents using Retrieval-Augmented Generation (RAG) technology.

## Overview

This system enables users to ask questions in Sanskrit and receive detailed, context-aware answers from a collection of Sanskrit documents. It combines modern AI technologies with classical Sanskrit text processing to create an intelligent interface for Sanskrit literature exploration.

## Features

- **Sanskrit Q&A Interface**: Ask questions in Sanskrit, get answers in Sanskrit
- **English Web Interface**: User-friendly English interface with Sanskrit question-answer fields
- **Document Processing**: Automatic PDF processing and text extraction
- **Vector Search**: Semantic similarity search across Sanskrit documents
- **Contextual Answers**: AI-generated responses with source attribution
- **Chat History**: Persistent conversation history with collapsible references
- **Debug Mode**: Advanced debugging features for development and troubleshooting
- **Sample Questions**: Pre-loaded example questions for quick testing

## System Requirements

### Hardware Requirements
- **CPU**: 4-core processor (8-core recommended)
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 5GB free space for models and documents
- **GPU**: Optional but recommended for faster response times

### Software Requirements
- **Python**: 3.8 or higher
- **Operating System**: Windows 10/11, Linux, or macOS
- **Web Browser**: Modern browser with JavaScript enabled

## Installation Instructions

### Step 1: Clone or Download the Repository
```bash
git clone <repository-url>
cd Sanskrit-RAG-System
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download Required Models
The system will automatically download required models on first run:
- `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`
- `google/flan-t5-base`

### Step 5: Prepare Sanskrit Documents
Place your Sanskrit PDF documents in the `data/sanskrit_docs/` directory:
```
data/
└── sanskrit_docs/
    ├── panchatantra_stories.pdf
    ├── niti_shastra_texts.pdf
    └── philosophical_treatises.pdf
```

## Usage Instructions

### Option 1: Web Interface (Recommended)

1. **Start the Web Interface**:
```bash
cd code
streamlit run web_interface_final.py
```

2. **Access the Interface**:
   - Open your browser to `http://localhost:8501`
   - Click "Load Documents" in the sidebar
   - Wait for documents to process (15-30 seconds)

3. **Ask Questions**:
   - Type your Sanskrit question in the text area
   - Click "Get Answer" button
   - View the Sanskrit answer with source references

### Option 2: Command Line Interface

1. **Run the Console Interface**:
```bash
cd code
python rag_system.py
```

2. **Interactive Mode**:
   - System loads documents automatically
   - Type Sanskrit questions when prompted
   - Type 'quit' to exit

### Option 3: Test Script

1. **Run Automated Tests**:
```bash
cd code
python test_rag_system.py
```

2. **View Results**:
   - System tests with sample Sanskrit questions
   - Displays processing time and answer quality
   - Useful for debugging and validation

## Sample Sanskrit Questions

Try these example questions to test the system:

1. **"मूर्खभृत्यस्य कथायां शंखनादः शर्करां कथं नाशयति?"**
   *(In the story of the foolish servant, how does the conch sound destroy the sugar?)*

2. **"संस्कृत साहित्य में नीति शास्त्र की महत्वपूर्ण रचनाएं कौन सी हैं?"**
   *(What are the important works of Niti Shastra in Sanskrit literature?)*

3. **"पंचतंत्र की कथाओं का उद्देश्य क्या है?"**
   *(What is the purpose of the stories in Panchatantra?)*

4. **"संस्कृत भाषा में धर्म और अर्थ का सम्बन्ध कैसा है?"**
   *(What is the relationship between dharma and artha in Sanskrit language?)*

## Configuration Options

### Document Processing Settings
- **Chunk Size**: 1000 characters (configurable)
- **Chunk Overlap**: 200 characters
- **Embedding Model**: paraphrase-multilingual-MiniLM-L12-v2
- **Vector Dimensions**: 384

### Retrieval Settings
- **Top-K Results**: 3 (configurable)
- **Context Length**: 1000 characters maximum
- **Similarity Threshold**: 0.7 minimum relevance

### Generation Settings
- **Language Model**: google/flan-t5-base
- **Max Response Length**: 500 tokens
- **Temperature**: 0.7 for balanced creativity
- **Language**: Sanskrit with scholarly tone

## Troubleshooting

### Common Issues

#### 1. "No documents found" error
- **Solution**: Ensure PDF files are in `data/sanskrit_docs/` directory
- **Check**: File extensions must be `.pdf`
- **Verify**: Files contain readable text (not just images)

#### 2. "Model download failed" error
- **Solution**: Check internet connection
- **Alternative**: Download models manually using HuggingFace CLI
- **Proxy**: Configure proxy settings if behind firewall

#### 3. "Out of memory" error
- **Solution**: Reduce batch size in rag_system.py
- **Alternative**: Use smaller embedding model
- **Hardware**: Consider upgrading RAM or using GPU

#### 4. "Answers not visible" in web interface
- **Solution**: Use the latest `web_interface_final.py`
- **Debug**: Enable debug mode in sidebar
- **Browser**: Try different browser or clear cache

#### 5. PowerShell command errors
- **Solution**: Use semicolon (`;`) instead of `&&` in PowerShell
- **Example**: `cd path; streamlit run file.py`
- **Alternative**: Use Command Prompt or Git Bash

### Performance Optimization

#### For Faster Response Times
- Use SSD storage for document processing
- Enable GPU acceleration if available
- Reduce context length for quicker generation
- Pre-load documents during startup

#### For Better Accuracy
- Increase top-k retrieval to 5-7 results
- Use larger language models (flan-t5-large)
- Expand context window to 2000 characters
- Fine-tune embeddings on Sanskrit corpus

## Development Guide

### Project Structure
```
Sanskrit-RAG-System/
├── code/                          # Source code
│   ├── rag_system.py             # Core RAG implementation
│   ├── web_interface_final.py    # Streamlit web interface
│   ├── test_rag_system.py        # Testing utilities
│   ├── document_loader.py          # PDF processing
│   ├── embeddings.py              # Embedding generation
│   ├── vector_store.py            # Vector storage
│   └── generator.py               # LLM integration
├── data/                          # Data directory
│   └── sanskrit_docs/            # Sanskrit PDF documents
├── report/                        # Documentation
│   └── Sanskrit_RAG_Technical_Report.md
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

### Adding New Features
1. **New Document Types**: Extend `document_loader.py`
2. **Different Models**: Modify `embeddings.py` and `generator.py`
3. **UI Enhancements**: Update `web_interface_final.py`
4. **New Languages**: Extend preprocessing in `rag_system.py`

### Testing
```bash
# Run all tests
python -m pytest tests/

# Test specific component
python test_rag_system.py

# Performance benchmarking
python benchmark.py
```

## Contributing

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable names in English
- Add docstrings for all functions
- Include type hints where applicable

### Documentation
- Update README for new features
- Add inline comments for complex logic
- Maintain changelog for versions
- Include usage examples

## License

This project is open source. Please check the LICENSE file for details.

## Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the technical report in `report/` directory
3. Create an issue in the repository
4. Contact the development team

## Acknowledgments

- HuggingFace for transformer models
- Streamlit for the web framework
- FAISS team for vector search capabilities
- Sanskrit scholars for document curation
- Open source community for continuous improvements

---

**🕉️ Sanskrit RAG System - Digital Revival of Ancient Wisdom**

*Bringing the wisdom of Sanskrit literature to the digital age through AI-powered question-answering.*