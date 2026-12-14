<p align="center">
  <img src="assets/banner/banner.gif" width="100%" alt="Syed Hadi Hassan — AI Engineer. Animated banner: the name in a geometric sans-serif over a grainy bluish-black haze, with a focus word that types itself out and backspaces in turn (machine learning, deep learning, generative AI, agentic systems, intelligent systems) and a faint signal trace.">
</p>

<p align="center">
  <b>AI Engineer</b> &nbsp;·&nbsp; Machine Learning &nbsp;·&nbsp; Deep Learning &nbsp;·&nbsp; Generative AI &nbsp;·&nbsp; Intelligent Agents
  <br>
  <sub>BS Artificial Intelligence, Air University · Islamabad, Pakistan · Class of 2027</sub>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/syed-hadi-hassan-098866253/"><img src="https://img.shields.io/badge/LinkedIn-Syed%20Hadi%20Hassan-161B26?style=for-the-badge&labelColor=0A66C2&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI0U5RUNFMyIgZD0iTTMuMiA4LjhoMy42VjIxSDMuMnpNNSAzYTIuMSAyLjEgMCAxIDEgMCA0LjJBMi4xIDIuMSAwIDAgMSA1IDN6TTkuNCA4LjhoMy40djEuN2MuNi0xLjEgMi0yIDMuOS0yIDMuNCAwIDQuNyAyLjEgNC43IDUuN1YyMWgtMy42di02LjFjMC0xLjktLjUtMy4xLTIuMi0zLjEtMS44IDAtMi42IDEuMy0yLjYgMy4xVjIxSDkuNHoiLz48L3N2Zz4%3D" alt="LinkedIn: Syed Hadi Hassan"></a>
  &nbsp;
  <a href="https://github.com/Quantumcluse"><img src="https://img.shields.io/badge/GitHub-Quantumcluse-161B26?style=for-the-badge&labelColor=24292F&logo=github&logoColor=white" alt="GitHub: Quantumcluse"></a>
</p>

<img src="assets/ui/divider.svg" width="100%" alt="">

## About

I'm Syed Hadi Hassan, a final-year BS Artificial Intelligence student at Air University, Islamabad. I work as an AI engineer in the practical sense: the model is one part of the job, and the rest is getting data into shape, evaluating results on data the model hasn't seen, and building the software around it so it can actually be used.

My work so far spans classical machine learning and deep learning — feature engineering and model comparison on EEG signals, CNN and CNN-LSTM architectures — and the parts of AI built around language: retrieval, embeddings and agents. I've built a multi-agent system in which a coordinator plans each query and delegates to research, analysis and memory agents, and a retrieval engine that matches a free-text prompt to verses using sentence embeddings and FAISS. The direction I'm heading in is LLM application development: retrieval-augmented generation, agentic workflows with tool use and memory, and the evaluation that tells you whether either is working.

I'm equally interested in the engineering that makes AI usable — backend services, APIs, deployment and MLOps. I've built a JWT-authenticated Node.js / MongoDB backend with role-based access control, and I spent nine months as a C++ developer on ZCAD at Zixel in Shanghai, working on its piping module and automatic pipe routing inside a large existing codebase. Before that, as an intern at Siber Koza International, I built agentic AI for cybersecurity: LangChain agents and n8n workflows.

I learn by building: prototype, measure against a held-out baseline, then look closely at where it breaks. Alongside LLM and agent work, I've been prototyping computer vision pipelines — OpenCV preprocessing and YOLO model benchmarking.

<img src="assets/ui/divider.svg" width="100%" alt="">

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot"><img src="assets/projects/mirage.png" width="100%" alt="Pipeline: decoy sessions and SYN probes, six-feature logistic threat score, tarpit delay and timed DROP rules, hash-chained evidence with ECDSA-signed checkpoints"></a>

### [Mirage](https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot)

An adaptive deception honeypot that scores attacker behaviour, slows and blocks hostile sources, and keeps a signed evidence log that can be verified offline.<br>
<sub>185 tests in CI.</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator"><img src="assets/projects/epigrid.png" width="100%" alt="Pipeline: 2000 by 2000 SEIRD grid, row-strip decomposition with halo exchange, threaded, Numba, multiprocessing, MPI and GPU engines, Numba 12x speedup with bit-identical results"></a>

### [EpiGrid](https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator)

One spatial SEIRD epidemic model run on six parallel, distributed and GPU engines, all bit-identical to the sequential run.<br>
<sub>Numba: 12.0× on a 2000 × 2000 grid.</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/Driver-Drowsiness-Detection-System"><img src="assets/projects/drowsiness.png" width="100%" alt="Pipeline: 30-channel EEG, time-domain and band-power features (270), six models, XGBoost 86.2% on held-out data"></a>

### [Driver Drowsiness Detection](https://github.com/Quantumcluse/Driver-Drowsiness-Detection-System)

Classifies alert and drowsy states from 30-channel EEG, comparing classical models with exploratory CNN and CNN+LSTM runs.<br>
<sub>XGBoost: 86.2% on a held-out split.</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/multi-agent-chat-system-KRR"><img src="assets/projects/multi-agent.png" width="100%" alt="Architecture: user question to coordinator (classify, plan) to research, analysis and memory agents, to synthesis and a decision log"></a>

### [Multi-Agent Chat System](https://github.com/Quantumcluse/multi-agent-chat-system-KRR)

A coordinator plans each question and delegates to research, analysis and memory agents, logging every routing decision.<br>
<sub>Course project.</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/rarity-labs"><img src="assets/projects/rarity-labs.png" width="100%" alt="Pipeline: Wikipedia pageviews and curated facts, an offline Python build with validation, four answer pools shipped as JSON packs, played in a React and TypeScript engine checked by golden tests"></a>

### [Rarity Labs](https://github.com/Quantumcluse/rarity-labs)

A fast trivia game where rarer answers score more, built on validated content from an offline Python data pipeline.<br>
<sub>Python and TypeScript share golden tests.</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/Tadabbur"><img src="assets/projects/tadabbur.png" width="100%" alt="Pipeline: free-text feeling, MiniLM or GloVe embedding, FAISS top-k search with VADER filter, verse with reference and a Gemini reflection"></a>

### [Tadabbur](https://github.com/Quantumcluse/Tadabbur)

Semantic retrieval that matches a feeling described in free text to relevant Qur'anic verses.<br>
<sub>Notebook prototypes; MiniLM embeddings with FAISS.</sub>
</td>
</tr>
</table>

<p align="center"><sub>Also: <a href="https://github.com/Quantumcluse/AI-Genius">AI-Genius</a> (Express / MongoDB backend with JWT and role-based access) · <a href="https://github.com/Quantumcluse/aipdd-cv-prototyping">cv-prototyping</a> (OpenCV and YOLOv8 benchmarking) · <a href="https://github.com/Quantumcluse?tab=repositories">all repositories</a></sub></p>

<img src="assets/ui/divider.svg" width="100%" alt="">

## Experience

<table>
<tr>
<td width="30%" valign="top">
<b>CAD Developer</b><br>
Zixel · Shanghai<br>
<sub>Oct 2025 – Jun 2026 · 9 months</sub>
</td>
<td valign="top">
C++ developer on <b>ZCAD</b>, Zixel's CAD product; my longest role so far.<br>
• Worked on the piping module, including automatic pipe routing.<br>
• Worked on state-machine logic in the application.<br>
• Built on Parasolid and ZGM services for geometry and topology, with Qt and CMake.<br>
• Tracked down and fixed defects inside a large, long-lived engineering codebase.<br>
<img src="https://img.shields.io/badge/C%2B%2B-1F5FAF?style=flat-square&logo=cplusplus&logoColor=E7ECF4" alt="C++"> <img src="https://img.shields.io/badge/Qt-1F5FAF?style=flat-square&logo=qt&logoColor=E7ECF4" alt="Qt"> <img src="https://img.shields.io/badge/CMake-1F5FAF?style=flat-square&logo=cmake&logoColor=E7ECF4" alt="CMake"> <img src="https://img.shields.io/badge/Parasolid-1F5FAF?style=flat-square" alt="Parasolid"> <img src="https://img.shields.io/badge/ZGM%20services-1F5FAF?style=flat-square" alt="ZGM services"> <img src="https://img.shields.io/badge/CAD-1F5FAF?style=flat-square" alt="CAD">
</td>
</tr>
<tr>
<td width="30%" valign="top">
<b>AI/ML Intern · Agentic AI</b><br>
Siber Koza International<br>
<sub>Jul 2025 – Sep 2025 · 3 months</sub>
</td>
<td valign="top">
Built agentic AI systems for <b>cybersecurity</b> use cases.<br>
• Built LLM agents in LangChain: prompt chains, tool and function calling, and memory, applied to security tasks.<br>
• Automated security workflows in n8n, putting LLM steps between triggers, data sources and the services they act on.<br>
• Designed how agents plan a task, call tools and hand structured results back to the rest of the workflow.<br>
<img src="https://img.shields.io/badge/LangChain-1F5FAF?style=flat-square&logo=langchain&logoColor=E7ECF4" alt="LangChain"> <img src="https://img.shields.io/badge/n8n-1F5FAF?style=flat-square&logo=n8n&logoColor=EA4B71" alt="n8n"> <img src="https://img.shields.io/badge/LLM%20agents-1F5FAF?style=flat-square" alt="LLM agents"> <img src="https://img.shields.io/badge/Tool%20calling-1F5FAF?style=flat-square" alt="Tool calling"> <img src="https://img.shields.io/badge/Python-1F5FAF?style=flat-square&logo=python&logoColor=E7ECF4" alt="Python"> <img src="https://img.shields.io/badge/Cybersecurity-1F5FAF?style=flat-square" alt="Cybersecurity">
</td>
</tr>
</table>

<img src="assets/ui/divider.svg" width="100%" alt="">

## Technical skillset

<sub><img src="https://img.shields.io/badge/%20-1F5FAF?style=flat-square" alt="blue"> used in my public projects &nbsp; <img src="https://img.shields.io/badge/%20-161B26?style=flat-square" alt="dark slate"> wider AI engineering stack. No proficiency levels implied.</sub>

#### AI engineering

<table>
<tr>
<td width="22%" valign="top"><b>Generative AI & LLMs</b></td>
<td><img src="https://img.shields.io/badge/OpenAI%20API-161B26?style=flat-square" alt="OpenAI API"> <img src="https://img.shields.io/badge/Claude-161B26?style=flat-square&logo=claude&logoColor=D97757" alt="Claude"> <img src="https://img.shields.io/badge/Gemini-1F5FAF?style=flat-square&logo=googlegemini&logoColor=8E75B2" alt="Gemini"> <img src="https://img.shields.io/badge/Hugging%20Face%20Transformers-161B26?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Hugging Face Transformers"> <img src="https://img.shields.io/badge/Ollama-161B26?style=flat-square&logo=ollama&logoColor=E7ECF4" alt="Ollama"> <img src="https://img.shields.io/badge/vLLM-161B26?style=flat-square&logo=vllm&logoColor=30A2FF" alt="vLLM"> <img src="https://img.shields.io/badge/llama.cpp-161B26?style=flat-square" alt="llama.cpp"><br><sub>LLMs · prompt engineering · structured outputs · function & tool calling · fine-tuning · PEFT · LoRA / QLoRA · quantization · multimodal models · open-weight models</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Agentic AI & orchestration</b></td>
<td><img src="https://img.shields.io/badge/LangChain-161B26?style=flat-square&logo=langchain&logoColor=7FC8FF" alt="LangChain"> <img src="https://img.shields.io/badge/LangGraph-161B26?style=flat-square&logo=langgraph&logoColor=7FC8FF" alt="LangGraph"> <img src="https://img.shields.io/badge/LlamaIndex-161B26?style=flat-square" alt="LlamaIndex"> <img src="https://img.shields.io/badge/CrewAI-161B26?style=flat-square&logo=crewai&logoColor=FF5A50" alt="CrewAI"> <img src="https://img.shields.io/badge/AutoGen-161B26?style=flat-square" alt="AutoGen"> <img src="https://img.shields.io/badge/Semantic%20Kernel-161B26?style=flat-square" alt="Semantic Kernel"> <img src="https://img.shields.io/badge/Model%20Context%20Protocol-161B26?style=flat-square&logo=modelcontextprotocol&logoColor=E7ECF4" alt="Model Context Protocol"> <img src="https://img.shields.io/badge/DSPy-161B26?style=flat-square" alt="DSPy"> <img src="https://img.shields.io/badge/n8n-161B26?style=flat-square&logo=n8n&logoColor=EA4B71" alt="n8n"><br><sub>multi-agent systems · agentic workflows · tool-using agents · agent memory · planning & reasoning · workflow orchestration · human-in-the-loop</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>RAG & vector search</b></td>
<td><img src="https://img.shields.io/badge/FAISS-1F5FAF?style=flat-square&logo=meta&logoColor=0467DF" alt="FAISS"> <img src="https://img.shields.io/badge/Sentence%20Transformers-1F5FAF?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Sentence Transformers"> <img src="https://img.shields.io/badge/Chroma-161B26?style=flat-square" alt="Chroma"> <img src="https://img.shields.io/badge/Qdrant-161B26?style=flat-square&logo=qdrant&logoColor=DC244C" alt="Qdrant"> <img src="https://img.shields.io/badge/Pinecone-161B26?style=flat-square" alt="Pinecone"> <img src="https://img.shields.io/badge/Weaviate-161B26?style=flat-square" alt="Weaviate"> <img src="https://img.shields.io/badge/Milvus-161B26?style=flat-square&logo=milvus&logoColor=00A1EA" alt="Milvus"><br><sub>retrieval-augmented generation · embeddings · semantic search · hybrid search · reranking · chunking strategies · knowledge bases</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Machine learning & deep learning</b></td>
<td><img src="https://img.shields.io/badge/PyTorch-161B26?style=flat-square&logo=pytorch&logoColor=EE4C2C" alt="PyTorch"> <img src="https://img.shields.io/badge/TensorFlow-1F5FAF?style=flat-square&logo=tensorflow&logoColor=FF6F00" alt="TensorFlow"> <img src="https://img.shields.io/badge/Keras-1F5FAF?style=flat-square&logo=keras&logoColor=D00000" alt="Keras"> <img src="https://img.shields.io/badge/scikit--learn-1F5FAF?style=flat-square&logo=scikitlearn&logoColor=F7931E" alt="scikit-learn"> <img src="https://img.shields.io/badge/XGBoost-1F5FAF?style=flat-square" alt="XGBoost"> <img src="https://img.shields.io/badge/LightGBM-161B26?style=flat-square" alt="LightGBM"> <img src="https://img.shields.io/badge/CatBoost-161B26?style=flat-square" alt="CatBoost"> <img src="https://img.shields.io/badge/JAX-161B26?style=flat-square" alt="JAX"> <img src="https://img.shields.io/badge/NumPy-1F5FAF?style=flat-square&logo=numpy&logoColor=4DABCF" alt="NumPy"> <img src="https://img.shields.io/badge/pandas-1F5FAF?style=flat-square&logo=pandas&logoColor=E70488" alt="pandas"> <img src="https://img.shields.io/badge/SciPy-1F5FAF?style=flat-square&logo=scipy&logoColor=8CAAE6" alt="SciPy"> <img src="https://img.shields.io/badge/Polars-161B26?style=flat-square&logo=polars&logoColor=0075FF" alt="Polars"><br><sub>feature engineering · model evaluation · gradient boosting · CNNs · LSTMs · transformers · signal processing</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Natural language processing</b></td>
<td><img src="https://img.shields.io/badge/NLTK-1F5FAF?style=flat-square" alt="NLTK"> <img src="https://img.shields.io/badge/spaCy-161B26?style=flat-square&logo=spacy&logoColor=09A3D5" alt="spaCy"> <img src="https://img.shields.io/badge/Hugging%20Face-161B26?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Hugging Face"><br><sub>text classification · sentiment analysis · named entity recognition · text embeddings · semantic similarity · information retrieval · text preprocessing</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Computer vision</b></td>
<td><img src="https://img.shields.io/badge/OpenCV-1F5FAF?style=flat-square&logo=opencv&logoColor=5C3EE8" alt="OpenCV"> <img src="https://img.shields.io/badge/Ultralytics%20YOLO-1F5FAF?style=flat-square&logo=ultralytics&logoColor=E7ECF4" alt="Ultralytics YOLO"> <img src="https://img.shields.io/badge/TorchVision-161B26?style=flat-square&logo=pytorch&logoColor=EE4C2C" alt="TorchVision"><br><sub>object detection · image classification · segmentation · image processing · OCR · multimodal vision</sub></td>
</tr>
</table>

#### Engineering & infrastructure

<table>
<tr>
<td width="22%" valign="top"><b>Languages</b></td>
<td><img src="https://img.shields.io/badge/Python-1F5FAF?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/C%2B%2B-1F5FAF?style=flat-square&logo=cplusplus&logoColor=00599C" alt="C++"> <img src="https://img.shields.io/badge/JavaScript-1F5FAF?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript"> <img src="https://img.shields.io/badge/TypeScript-161B26?style=flat-square&logo=typescript&logoColor=3178C6" alt="TypeScript"> <img src="https://img.shields.io/badge/SQL-161B26?style=flat-square" alt="SQL"> <img src="https://img.shields.io/badge/Bash-161B26?style=flat-square&logo=gnubash&logoColor=4EAA25" alt="Bash"></td>
</tr>
<tr>
<td width="22%" valign="top"><b>MLOps & LLMOps</b></td>
<td><img src="https://img.shields.io/badge/MLflow-161B26?style=flat-square&logo=mlflow&logoColor=0194E2" alt="MLflow"> <img src="https://img.shields.io/badge/Weights%20%26%20Biases-161B26?style=flat-square&logo=weightsandbiases&logoColor=FFBE00" alt="Weights & Biases"> <img src="https://img.shields.io/badge/DVC-161B26?style=flat-square&logo=dvc&logoColor=13ADC7" alt="DVC"> <img src="https://img.shields.io/badge/ONNX-161B26?style=flat-square&logo=onnx&logoColor=005CED" alt="ONNX"> <img src="https://img.shields.io/badge/TensorRT-161B26?style=flat-square&logo=nvidia&logoColor=76B900" alt="TensorRT"> <img src="https://img.shields.io/badge/BentoML-161B26?style=flat-square&logo=bentoml&logoColor=E7ECF4" alt="BentoML"> <img src="https://img.shields.io/badge/Docker-1F5FAF?style=flat-square&logo=docker&logoColor=2496ED" alt="Docker"> <img src="https://img.shields.io/badge/Kubernetes-161B26?style=flat-square&logo=kubernetes&logoColor=326CE5" alt="Kubernetes"> <img src="https://img.shields.io/badge/GitHub%20Actions-1F5FAF?style=flat-square&logo=githubactions&logoColor=2088FF" alt="GitHub Actions"><br><sub>experiment tracking · model serving · model monitoring · evaluation · CI/CD</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Backend & APIs</b></td>
<td><img src="https://img.shields.io/badge/FastAPI-1F5FAF?style=flat-square&logo=fastapi&logoColor=009688" alt="FastAPI"> <img src="https://img.shields.io/badge/Flask-161B26?style=flat-square&logo=flask&logoColor=3BABC3" alt="Flask"> <img src="https://img.shields.io/badge/Django-161B26?style=flat-square&logo=django&logoColor=44B78B" alt="Django"> <img src="https://img.shields.io/badge/Node.js-1F5FAF?style=flat-square&logo=nodedotjs&logoColor=5FA04E" alt="Node.js"> <img src="https://img.shields.io/badge/Express-1F5FAF?style=flat-square&logo=express&logoColor=E7ECF4" alt="Express"> <img src="https://img.shields.io/badge/MongoDB-1F5FAF?style=flat-square&logo=mongodb&logoColor=47A248" alt="MongoDB"> <img src="https://img.shields.io/badge/PostgreSQL-161B26?style=flat-square&logo=postgresql&logoColor=4169E1" alt="PostgreSQL"> <img src="https://img.shields.io/badge/MySQL-161B26?style=flat-square&logo=mysql&logoColor=4479A1" alt="MySQL"> <img src="https://img.shields.io/badge/Redis-161B26?style=flat-square&logo=redis&logoColor=FF4438" alt="Redis"> <img src="https://img.shields.io/badge/JWT-1F5FAF?style=flat-square&logo=jsonwebtokens&logoColor=E7ECF4" alt="JWT"><br><sub>REST APIs · authentication & RBAC · API integration · backend architecture</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Data</b></td>
<td><img src="https://img.shields.io/badge/Apache%20Spark-161B26?style=flat-square&logo=apachespark&logoColor=E25A1C" alt="Apache Spark"> <img src="https://img.shields.io/badge/Apache%20Kafka-161B26?style=flat-square&logo=apachekafka&logoColor=E7ECF4" alt="Apache Kafka"> <img src="https://img.shields.io/badge/Apache%20Airflow-161B26?style=flat-square&logo=apacheairflow&logoColor=017CEE" alt="Apache Airflow"> <img src="https://img.shields.io/badge/Matplotlib-1F5FAF?style=flat-square" alt="Matplotlib"> <img src="https://img.shields.io/badge/Plotly-161B26?style=flat-square&logo=plotly&logoColor=7A76FF" alt="Plotly"><br><sub>exploratory data analysis · preprocessing · statistical modelling · data pipelines · visualization</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Cloud & infrastructure</b></td>
<td><img src="https://img.shields.io/badge/AWS-161B26?style=flat-square" alt="AWS"> <img src="https://img.shields.io/badge/Google%20Cloud-161B26?style=flat-square&logo=googlecloud&logoColor=4285F4" alt="Google Cloud"> <img src="https://img.shields.io/badge/Azure-161B26?style=flat-square" alt="Azure"> <img src="https://img.shields.io/badge/Linux-161B26?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux"> <img src="https://img.shields.io/badge/NVIDIA%20GPUs-161B26?style=flat-square&logo=nvidia&logoColor=76B900" alt="NVIDIA GPUs"><br><sub>cloud AI services · GPU computing · containers</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>Tools</b></td>
<td><img src="https://img.shields.io/badge/Jupyter-1F5FAF?style=flat-square&logo=jupyter&logoColor=F37626" alt="Jupyter"> <img src="https://img.shields.io/badge/Google%20Colab-1F5FAF?style=flat-square&logo=googlecolab&logoColor=F9AB00" alt="Google Colab"> <img src="https://img.shields.io/badge/Git-1F5FAF?style=flat-square&logo=git&logoColor=F03C2E" alt="Git"> <img src="https://img.shields.io/badge/GitHub-1F5FAF?style=flat-square&logo=github&logoColor=E7ECF4" alt="GitHub"> <img src="https://img.shields.io/badge/VS%20Code-161B26?style=flat-square" alt="VS Code"> <img src="https://img.shields.io/badge/Antigravity-161B26?style=flat-square" alt="Antigravity"> <img src="https://img.shields.io/badge/Postman-161B26?style=flat-square&logo=postman&logoColor=FF6C37" alt="Postman"> <img src="https://img.shields.io/badge/Conda-161B26?style=flat-square&logo=anaconda&logoColor=44A833" alt="Conda"><br><sub>virtual environments</sub></td>
</tr>
<tr>
<td width="22%" valign="top"><b>C++ & CAD software</b></td>
<td><img src="https://img.shields.io/badge/C%2B%2B-1F5FAF?style=flat-square&logo=cplusplus&logoColor=00599C" alt="C++"> <img src="https://img.shields.io/badge/Qt-1F5FAF?style=flat-square&logo=qt&logoColor=41CD52" alt="Qt"> <img src="https://img.shields.io/badge/CMake-1F5FAF?style=flat-square&logo=cmake&logoColor=E7ECF4" alt="CMake"> <img src="https://img.shields.io/badge/Parasolid-1F5FAF?style=flat-square" alt="Parasolid"> <img src="https://img.shields.io/badge/ZGM%20services-1F5FAF?style=flat-square" alt="ZGM services"> <img src="https://img.shields.io/badge/CAD-1F5FAF?style=flat-square" alt="CAD"><br><sub>piping design · automatic pipe routing · state machines · computational geometry · topology · debugging large existing codebases</sub></td>
</tr>
</table>

<img src="assets/ui/divider.svg" width="100%" alt="">

## Activity

<!-- Rendered daily by .github/workflows/snake.yml onto the `output` branch.
     Fallback if the workflow is disabled: point both sources at
     assets/snake-fallback-dark.svg and assets/snake-fallback-light.svg -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-light.svg">
  <img alt="Contribution calendar for the last year, with a snake moving across it and eating each day that has contributions" src="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-light.svg">
</picture>

<p align="center"><sub>Syed Hadi Hassan · Islamabad · <a href="https://www.linkedin.com/in/syed-hadi-hassan-098866253/">LinkedIn</a></sub></p>
