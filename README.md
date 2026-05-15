# LLM File Assistant

This project demonstrates how an LLM can call tools to work with files.

The system can:

• Read resume files (TXT, PDF, DOCX)

• List files inside a folder

• Search keywords inside resume

• Create structured output


Project Files:

fs_tools.py  
Contains file handling functions  

llm_file_assistant.py  
Connects user query with tools  


How to run project:

1. Install libraries

pip install -r requirements.txt


2. Run assistant

python llm_file_assistant.py


Example queries:

list resumes

read resume

python skill


Folder structure:

llm-file-assistant
│
├── fs_tools.py
├── llm_file_assistant.py
├── requirements.txt
├── README.md
└── resumes
