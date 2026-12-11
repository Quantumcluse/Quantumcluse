<p align="center">
  <img src="assets/banner/banner.gif" width="100%" alt="Syed Hadi Hassan — AI Engineer. Animated banner: the name in a geometric sans-serif over a grainy bluish-black haze, with a focus word that types itself out and backspaces in turn (machine learning, deep learning, generative AI, agentic systems, intelligent systems) and a faint signal trace.">
</p>

<p align="center">
  <b>AI Engineer</b> &nbsp;·&nbsp; Machine Learning &nbsp;·&nbsp; Deep Learning &nbsp;·&nbsp; Generative AI &nbsp;·&nbsp; C++ CAD Development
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

<img src="assets/ui/about.png" width="100%" alt="Studying: BS Artificial Intelligence, Air University, 2023 to 2027. Focus: LLM apps and agentic AI; RAG, deep learning and computer vision. Based in: Islamabad, Pakistan, UTC+5.">

<img src="assets/ui/divider.svg" width="100%" alt="">

## Engineering highlights

<img src="assets/ui/highlights.png" width="100%" alt="Twelve highlight tiles: 86.2% XGBoost accuracy on EEG drowsiness (stratified 20% hold-out, 405 samples); 270 engineered EEG features; 9 months of C++ CAD development on ZCAD at Zixel, Shanghai: piping module and automatic pipe routing; 4 cooperating agents; 6,436 verse records indexed with MiniLM and FAISS; 12.0x Numba speedup on a 2000 by 2000 SEIRD grid; 6 bit-identical parallel engines; 185 tests passing for the Mirage honeypot; 6 models evaluated; 3 months of agentic AI for cybersecurity at Siber Koza International with LangChain agents and n8n workflows; 4 decoy services (SSH, FTP, Telnet, HTTP) feeding Mirage's threat score; 170 ms per image for YOLOv8n against 727 ms for YOLOv8m.">

- **9 months of C++ CAD development** — on ZCAD at Zixel, Shanghai: the piping module, automatic pipe routing and state-machine logic, built on Parasolid, ZGM services, Qt and CMake. Plus a three-month AI/ML internship: 12 months in industry overall.
- **Agentic AI for cybersecurity** — three months at Siber Koza International building LLM agents with LangChain and automating security workflows in n8n.
- **86.2% accuracy** — XGBoost on 270 hand-engineered EEG features, stratified 20% hold-out (405 samples, macro F1 0.86). Five other models were compared on the same split; the deep-learning runs are reported as exploratory. <sub>[repo](https://github.com/Quantumcluse/Driver-Drowsiness-Detection-Syestem)</sub>
- **Four-agent architecture** — a coordinator plans and routes work to research, analysis and memory agents over a logged message protocol, run through five documented test scenarios. <sub>[repo](https://github.com/Quantumcluse/multi-agent-chat-system-KRR)</sub>
- **6,436 records indexed** for semantic search with MiniLM sentence embeddings and FAISS. <sub>[repo](https://github.com/Quantumcluse/Tadabbur)</sub>
- **YOLOv8 benchmark** — nano vs medium: 170 ms vs 727 ms per image in a lab run, alongside OpenCV preprocessing and defect-detection pipelines. <sub>[repo](https://github.com/Quantumcluse/aipdd-cv-prototyping)</sub>
- **12.0× speedup** — EpiGrid's Numba engine runs a 2000 × 2000 SEIRD epidemic grid in 7.3 ms per simulated day against an 87 ms NumPy baseline; six engines (sequential, threads, Numba, shared-memory processes, message passing, GPU) all produce bit-identical grids. <sub>[repo](https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator)</sub>
- **3.1× message-passing speedup** — EpiGrid's distributed engine on the same 2000 × 2000 grid (87 → 28.2 ms per simulated day), with halo exchange between row strips and every checksum matching the sequential run. <sub>[repo](https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator)</sub>
- **185 tests passing** — Mirage, an adaptive deception honeypot with behavioral attacker scoring, tarpitting, timed firewall blocks and a signed, hash-chained evidence log, tested in CI on Linux. <sub>[repo](https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot)</sub>
- **Verifiable evidence chain** — Mirage logs every event into a SHA-256 hash chain with ECDSA-signed checkpoints from its own PKI, checked by an offline verifier; passwords are stored only as HMAC fingerprints. <sub>[repo](https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot)</sub>
- **Three-role access control** — AI-Genius, an Express / MongoDB backend with JWT access and refresh tokens and admin, premium and free tiers. <sub>[repo](https://github.com/Quantumcluse/AI-Genius)</sub>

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

## Activity

<!-- Rendered daily by .github/workflows/snake.yml onto the `output` branch.
     Fallback if the workflow is disabled: point both sources at
     assets/snake-fallback-dark.svg and assets/snake-fallback-light.svg -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-light.svg">
  <img alt="Contribution calendar for the last year, with a snake moving across it and eating each day that has contributions" src="https://raw.githubusercontent.com/Quantumcluse/Quantumcluse/output/snake-light.svg">
</picture>

<img src="assets/ui/divider.svg" width="100%" alt="">

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot"><img src="assets/projects/mirage.png" width="100%" alt="Pipeline: decoy sessions and SYN probes, six-feature logistic threat score, tarpit delay and timed DROP rules, hash-chained evidence with ECDSA-signed checkpoints"></a>

### [Mirage](https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot)

An adaptive deception honeypot that profiles attackers, slows them down, then blocks them, and keeps evidence that can be verified offline.

**Approach** — asyncio decoys (SSH, FTP, Telnet, HTTP) plus a passive SYN sensor feed a six-feature logistic score per source. Replies are tarpitted by `2.5 s × score`; attributed sources over the threshold get escalating, timed firewall `DROP` rules. Every event goes into a SHA-256 hash chain whose head is signed with a certificate from Mirage's own PKI.<br>
**Result** — 185 unit and integration tests passing in CI on Linux; offline verifier, encrypted evidence archives, and passwords stored only as HMAC fingerprints. Dry-run by default.

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/asyncio-161B26?style=flat-square" alt="asyncio"> <img src="https://img.shields.io/badge/OpenSSL%20PKI-161B26?style=flat-square&logo=openssl&logoColor=E7ECF4" alt="OpenSSL PKI"> <img src="https://img.shields.io/badge/iptables-161B26?style=flat-square&logo=linux&logoColor=FCC624" alt="iptables"> <img src="https://img.shields.io/badge/Network%20security-161B26?style=flat-square" alt="Network security">
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator"><img src="assets/projects/epigrid.png" width="100%" alt="Pipeline: 2000 by 2000 SEIRD grid, row-strip decomposition with halo exchange, threaded, Numba, multiprocessing, MPI and GPU engines, Numba 12x speedup with bit-identical results"></a>

### [EpiGrid](https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator)

Runs one spatial SEIRD epidemic model on six execution engines to compare parallel and distributed computing techniques on the same problem.

**Approach** — row-strip domain decomposition with halo exchange and collective reductions across sequential, threaded, Numba, shared-memory multiprocessing, message-passing and CuPy engines, plus an mpi4py script. A counter-based RNG makes every engine bit-identical to the sequential run. Live FastAPI + WebSocket dashboard.<br>
**Result** — on a 2000 × 2000 grid: Numba 12.0× faster than the NumPy baseline (87 → 7.3 ms/day), message passing 3.1×. Built for a parallel & distributed computing course.

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/Numba-161B26?style=flat-square&logo=numba&logoColor=00A3E0" alt="Numba"> <img src="https://img.shields.io/badge/MPI-161B26?style=flat-square" alt="MPI"> <img src="https://img.shields.io/badge/CuPy%20%2F%20CUDA-161B26?style=flat-square&logo=nvidia&logoColor=76B900" alt="CuPy / CUDA"> <img src="https://img.shields.io/badge/FastAPI-161B26?style=flat-square&logo=fastapi&logoColor=009688" alt="FastAPI">
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/Driver-Drowsiness-Detection-Syestem"><img src="assets/projects/drowsiness.png" width="100%" alt="Pipeline: 30-channel EEG, time-domain and band-power features (270), six models, XGBoost 86.2% on held-out data"></a>

### [Driver Drowsiness Detection](https://github.com/Quantumcluse/Driver-Drowsiness-Detection-Syestem)

Classifies alert vs. drowsy states from brain activity rather than camera footage.

**Approach** — 30-channel EEG windows → five time-domain statistics and four Welch band powers per channel (270 features) → random forest, XGBoost, SVM and logistic regression, plus a 1D CNN and CNN+LSTM on the raw windows.<br>
**Result** — XGBoost: 86.2% accuracy, macro F1 0.86 on a stratified 20% hold-out (405 samples).

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/scikit--learn-161B26?style=flat-square&logo=scikitlearn&logoColor=F7931E" alt="scikit-learn"> <img src="https://img.shields.io/badge/XGBoost-161B26?style=flat-square" alt="XGBoost"> <img src="https://img.shields.io/badge/TensorFlow-161B26?style=flat-square&logo=tensorflow&logoColor=FF6F00" alt="TensorFlow"> <img src="https://img.shields.io/badge/SciPy-161B26?style=flat-square&logo=scipy&logoColor=8CAAE6" alt="SciPy"> <img src="https://img.shields.io/badge/EEG%20signals-161B26?style=flat-square" alt="EEG signals">
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/multi-agent-chat-system-KRR"><img src="assets/projects/multi-agent.png" width="100%" alt="Architecture: user question to coordinator (classify, plan) to research, analysis and memory agents, to synthesis and a decision log"></a>

### [Multi-Agent Chat System](https://github.com/Quantumcluse/multi-agent-chat-system-KRR)

Answers multi-part questions by splitting the work between specialised agents, with every decision traceable.

**Approach** — a coordinator scores query complexity, builds a step plan and routes typed messages to research, analysis and memory agents. Memory is hybrid: keyword search plus FAISS similarity search over hashed bag-of-words vectors.<br>
**Result** — five logged scenario runs (simple, complex, memory, multi-step, collaborative); Dockerfile and Compose setup. Built for a knowledge representation & reasoning course.

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/FAISS-161B26?style=flat-square&logo=meta&logoColor=0467DF" alt="FAISS"> <img src="https://img.shields.io/badge/Multi--agent-161B26?style=flat-square" alt="Multi-agent"> <img src="https://img.shields.io/badge/Docker-161B26?style=flat-square&logo=docker&logoColor=2496ED" alt="Docker">
</td>
</tr>
</table>

<details>
<summary><b>View more projects</b> &nbsp;<sub>Tadabbur · Dost · WhistleBlower · more on GitHub</sub></summary>
<br>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/Tadabbur"><img src="assets/projects/tadabbur.png" width="100%" alt="Pipeline: free-text feeling, MiniLM or GloVe embedding, FAISS top-k search with VADER filter, verse with reference and a Gemini reflection"></a>

### [Tadabbur](https://github.com/Quantumcluse/Tadabbur)

Finds Qur'anic verses that speak to how someone feels, described in their own words.

**Approach** — 6,436 English verse records embedded with `all-MiniLM-L6-v2` and searched with FAISS. A second variant averages GloVe vectors, filters candidates with VADER sentiment and prompts Gemini for a short reflection.<br>
**Result** — three notebook prototypes covering semantic search, emotion-prompted retrieval and an LLM-assisted helper.

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/Sentence%20Transformers-161B26?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Sentence Transformers"> <img src="https://img.shields.io/badge/FAISS-161B26?style=flat-square&logo=meta&logoColor=0467DF" alt="FAISS"> <img src="https://img.shields.io/badge/Gemini-161B26?style=flat-square&logo=googlegemini&logoColor=8E75B2" alt="Gemini"> <img src="https://img.shields.io/badge/NLTK%20VADER-161B26?style=flat-square" alt="NLTK VADER">
</td>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/Dost"><img src="assets/projects/dost.png" width="100%" alt="Planned pipeline: ESP32 microphone and Whisper speech-to-text, MiniLM intent matching with a confidence gate, fusion of intent with DHT22 and LDR sensor readings, reaction through an OLED face, servo and LED"></a>

### [Dost](https://github.com/Quantumcluse/Dost) <img src="https://img.shields.io/badge/in%20progress-1F5FAF?style=flat-square" alt="in progress">

A voice-controlled AI desk buddy on an ESP32 that answers quick questions and reacts with an animated face, taking the state of the room into account.

**Approach** — Whisper transcribes spoken commands, MiniLM sentence embeddings match them to intents (weather, arithmetic, emotion, room status, greeting), and a fusion engine combines the intent with live temperature, humidity and light readings to pick the reply and the face shown. FastAPI inference service, Streamlit dashboard, SQLite logging, PyInstaller build.<br>
**Status** — proposal and implementation plan published; a three-person team project. My part: the serial bridge, SQLite storage, Streamlit dashboard and packaging.

<img src="https://img.shields.io/badge/ESP32-161B26?style=flat-square&logo=espressif&logoColor=E7352C" alt="ESP32"> <img src="https://img.shields.io/badge/Whisper-161B26?style=flat-square&logo=openai&logoColor=E7ECF4" alt="Whisper"> <img src="https://img.shields.io/badge/Sentence%20Transformers-161B26?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Sentence Transformers"> <img src="https://img.shields.io/badge/FastAPI-161B26?style=flat-square&logo=fastapi&logoColor=009688" alt="FastAPI"> <img src="https://img.shields.io/badge/Streamlit-161B26?style=flat-square&logo=streamlit&logoColor=FF4B4B" alt="Streamlit"> <img src="https://img.shields.io/badge/SQLite-161B26?style=flat-square&logo=sqlite&logoColor=4FA3D9" alt="SQLite">
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Quantumcluse/whistleblower"><img src="assets/projects/whistleblower.png" width="100%" alt="Planned pipeline: audio from meetings, lectures and interviews, transcribed by a Whisper model into a text transcript"></a>

### [WhistleBlower](https://github.com/Quantumcluse/whistleblower) <img src="https://img.shields.io/badge/in%20progress-1F5FAF?style=flat-square" alt="in progress">

Speech-to-text transcription built on OpenAI's Whisper models, for meetings, lectures, interviews, podcasts and content creation.

**Status** — early stage; the code isn't published yet.

<img src="https://img.shields.io/badge/Python-161B26?style=flat-square&logo=python&logoColor=3776AB" alt="Python"> <img src="https://img.shields.io/badge/Whisper-161B26?style=flat-square&logo=openai&logoColor=E7ECF4" alt="Whisper"> <img src="https://img.shields.io/badge/Speech%20recognition-161B26?style=flat-square" alt="Speech recognition">
</td>
<td width="50%" valign="top">

### Also on GitHub

**[AI-Genius](https://github.com/Quantumcluse/AI-Genius)** — Express / MongoDB backend with JWT access and refresh tokens and three-role access control (admin, premium, free).

**[cv-prototyping](https://github.com/Quantumcluse/aipdd-cv-prototyping)** — OpenCV preprocessing, HSV defect detection, edge filtering and YOLOv8 model benchmarking, with a written system architecture.

<sub>→ [all repositories](https://github.com/Quantumcluse?tab=repositories)</sub>
</td>
</tr>
</table>
</details>

<p align="center">
  <img src="assets/ui/terminal.svg" width="100%" alt="Terminal replay of two recorded runs. mirage demo: decoys start on localhost in dry-run, twelve synthetic password guesses are labelled BRUTE_FORCE and skipped because the source is loopback, strict verification passes with 20 records and 4 signed checkpoints, and no plaintext password appears in the log. EpiGrid benchmark on a 2000 by 2000 grid: sequential 87.35 ms per day, Numba 7.26 ms (12.04x), message passing 28.22 ms (3.10x), and every checksum matches the sequential grid.">
  <br><sub>Replay of recorded runs from <a href="https://github.com/Quantumcluse/mirage-adaptive-deception-honeypot">Mirage</a> and <a href="https://github.com/Quantumcluse/epigrid-parallel-epidemic-simulator">EpiGrid</a>; figures from each repository's README.</sub>
</p>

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

<img src="assets/ui/footer.gif" width="100%" alt="Two demo effects taking turns: blue pixel flames in the style of the PlayStation Doom fire burn and die out, then a demoscene starfield rushes past before the fire relights.">

<p align="center"><sub>Syed Hadi Hassan · Islamabad · <a href="https://www.linkedin.com/in/syed-hadi-hassan-098866253/">LinkedIn</a></sub></p>
