# ResearchGenAI: A Multi-Agent AI Research and Development Assistant

An AI-powered research assistant that combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Multi-Agent Architecture to simplify academic research, document analysis, and intelligent information retrieval.

## About

ResearchGenAI is a Multi-Agent AI Research and Development Assistant designed to automate and simplify the process of analysing academic research papers. Traditional research activities involve manually reading lengthy documents, extracting relevant information, comparing findings, and identifying important concepts, which can be time-consuming.

This project addresses these challenges by developing an interactive AI-powered application that allows users to upload research papers in PDF format and ask questions using natural language.

The system extracts textual content from uploaded documents, performs text chunking, generates semantic embeddings, and stores them in a vector database for efficient similarity-based retrieval. The Retrieval-Augmented Generation (RAG) pipeline retrieves relevant information and combines it with user queries to generate context-aware responses using an integrated Large Language Model.

Additionally, the Multi-Agent Workflow coordinates specialized research tasks such as document analysis, information retrieval, summarization, and response generation. The application is developed using Python and Streamlit, providing an interactive and user-friendly research environment.

## Features

- AI-powered research paper analysis and document understanding.
- PDF upload and automated text extraction.
- Text chunking and semantic embedding generation.
- Vector database integration for similarity-based document retrieval.
- Retrieval-Augmented Generation (RAG) for context-aware question answering.
- LLM integration for intelligent natural-language response generation.
- Multi-Agent Workflow for coordinating specialized research tasks.
- Research paper summarization and information extraction.
- Interactive Streamlit-based user interface.
- Modular architecture for scalability and future enhancements.

## Requirements

- **Operating System:** Windows 10/11 or Ubuntu 64-bit.
- **Programming Language:** Python 3.10 or later.
- **Frontend Framework:** Streamlit for developing the interactive user interface.
- **LLM Integration:** Gemini API for Large Language Model-based response generation.
- **AI Framework:** LangChain for developing LLM and RAG-based workflows.
- **Embedding Models:** Sentence embedding models for semantic representation of document content.
- **Vector Database:** Vector database for storing embeddings and performing similarity-based retrieval.
- **PDF Processing:** PyMuPDF for extracting textual content from research papers.
- **Environment Management:** python-dotenv for managing API keys and environment variables.
- **Version Control:** Git and GitHub for source code management.
- **IDE:** Visual Studio Code for development, debugging, and project management.

## System Architecture

The ResearchGenAI architecture consists of the following major components:

1. Streamlit Interface and PDF Upload
2. PDF Text Extraction
3. Text Chunking and Embedding Generation
4. Vector Database and Retrieval
5. RAG and LLM Integration
6. Multi-Agent Workflow

The system processes uploaded research papers, retrieves relevant document information, and generates intelligent responses through coordinated AI components.


<img width="795" height="473" alt="Screenshot 2026-12-10 233946" src="https://github.com/user-attachments/assets/c6bc3930-3a6d-4f4c-a54f-318d9179bfae" />

## Output

### Output 1 – Home Page

The home page provides an interactive interface for uploading research papers and accessing the major functionalities of the application.

<img width="965" height="581" alt="Screenshot 2026-12-11 000355" src="https://github.com/user-attachments/assets/af212599-32b6-4f5c-9310-3588fcc1c89e" />



### Output 2 – Research Paper Summarization

This module generates concise and structured summaries of uploaded research papers, helping users understand the important concepts and findings.

<img width="886" height="477" alt="Screenshot 2026-12-11 000701" src="https://github.com/user-attachments/assets/76cb5ccf-f309-4055-8d8a-01b3338db265" />


### Output 3 – Query Processing and Response Generation

This module accepts natural-language questions and generates context-aware responses using the RAG pipeline and integrated LLM.

<img width="882" height="457" alt="Screenshot 2026-12-11 000927" src="https://github.com/user-attachments/assets/a57555b7-5d8d-4072-9122-8ef1edef930f" />


## Results and Impact

ResearchGenAI demonstrates the integration of Generative AI, semantic search, Retrieval-Augmented Generation, and Multi-Agent Architecture to simplify academic research activities. The application enables users to interact with research documents through natural-language queries and obtain relevant information without manually searching through lengthy papers.

The integration of vector-based retrieval and LLM-powered response generation provides a document-grounded question-answering workflow. Furthermore, the multi-agent architecture provides a modular foundation for organizing research-related tasks and extending the application's capabilities.

Overall, this project demonstrates the potential of AI-powered research assistants in reducing manual effort, improving information accessibility, and supporting efficient academic research and development activities.

## Articles Published / References

1. X. Dong, W. Bu, F. Cao, X. Zhang, and D. Zhang, "A Survey of LLM-based Agents: Theories, Technologies, Applications and Suggestions," China Academy of Information and Communications Technology, Beijing, China.

2. P. Omrani, A. Hosseini, K. Hooshanfar, Z. Ebrahimian, R. Toosi, and M. A. Akhaee, "Hybrid Retrieval-Augmented Generation Approach for LLMs Query Response Enhancement," 2024 10th International Conference on Web Research (ICWR), IEEE, 2024.

3. H. Kunder, D. C. M., S. S. Shetty, S. T. Sathyaprakash, and S. P. Poojary, "A Multimodal Retrieval-Augmented Generation System for Intelligent Document Processing and Study Assistance," 2026 International Conference on Artificial Intelligence and Data Engineering (AIDE), IEEE, 2026.

4. R. S. Kamath, P. G. Naik, and S. S. Jamsandekar, "Advancing Academic Research through Artificial Intelligence Driven Innovation and Gen AI Application," 2025 World Skills Conference on Universal Data Analytics and Sciences (WorldSUAS), IEEE, 2025.

5. C. F. Akuma, P. Hewage, A. Garg, and C. V. Amaechi, "AI Agents: A Comprehensive Review of Evolution, Architectures, Applications, and Future Directions," University of Greater Manchester, Bolton, UK.
