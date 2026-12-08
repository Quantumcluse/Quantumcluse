"""Build the README's technical-skillset tables from one list.

Every technology appears once. Badge colour carries one meaning:
    blue background     used in the owner's public repositories
    slate background    part of the wider AI engineering stack
Logos come from Simple Icons via Shields.io; where Simple Icons has no logo,
the badge is text-only in the same style.

usage:
    python assets/src/skills.py > assets/src/skills.html
"""
from urllib.parse import quote

CORE_BG, ECO_BG, LIGHT = "1F5FAF", "161B26", "E7ECF4"

# (label, simple-icons slug or None, brand hex or None, used_in_repos)
T = lambda label, slug=None, hexcol=None, core=False: (label, slug, hexcol, core)

AI = [
    ("Generative AI & LLMs", [
        T("OpenAI API"), T("Claude", "claude", "D97757"), T("Gemini", "googlegemini", "8E75B2", True),
        T("Hugging Face Transformers", "huggingface", "FFD21E"), T("Ollama", "ollama"),
        T("vLLM", "vllm", "30A2FF"), T("llama.cpp"),
    ], "LLMs · prompt engineering · structured outputs · function & tool calling · fine-tuning · "
       "PEFT · LoRA / QLoRA · quantization · multimodal models · open-weight models"),
    ("Agentic AI & orchestration", [
        T("LangChain", "langchain", "7FC8FF"), T("LangGraph", "langgraph", "7FC8FF"), T("LlamaIndex"),
        T("CrewAI", "crewai", "FF5A50"), T("AutoGen"), T("Semantic Kernel"),
        T("Model Context Protocol", "modelcontextprotocol"), T("DSPy"),
    ], "multi-agent systems · agentic workflows · tool-using agents · agent memory · planning & reasoning · "
       "workflow orchestration · human-in-the-loop"),
    ("RAG & vector search", [
        T("FAISS", "meta", "0467DF", True), T("Sentence Transformers", "huggingface", "FFD21E", True),
        T("Chroma"), T("Qdrant", "qdrant", "DC244C"), T("Pinecone"), T("Weaviate"), T("Milvus", "milvus", "00A1EA"),
    ], "retrieval-augmented generation · embeddings · semantic search · hybrid search · reranking · "
       "chunking strategies · knowledge bases"),
    ("Machine learning & deep learning", [
        T("PyTorch", "pytorch", "EE4C2C"), T("TensorFlow", "tensorflow", "FF6F00", True),
        T("Keras", "keras", "D00000", True), T("scikit-learn", "scikitlearn", "F7931E", True),
        T("XGBoost", core=True), T("LightGBM"), T("CatBoost"), T("JAX"),
        T("NumPy", "numpy", "4DABCF", True), T("pandas", "pandas", "E70488", True),
        T("SciPy", "scipy", "8CAAE6", True), T("Polars", "polars", "0075FF"),
    ], "feature engineering · model evaluation · gradient boosting · CNNs · LSTMs · transformers · "
       "signal processing"),
    ("Natural language processing", [
        T("NLTK", core=True), T("spaCy", "spacy", "09A3D5"), T("Hugging Face", "huggingface", "FFD21E"),
    ], "text classification · sentiment analysis · named entity recognition · text embeddings · "
       "semantic similarity · information retrieval · text preprocessing"),
    ("Computer vision", [
        T("OpenCV", "opencv", "5C3EE8", True), T("Ultralytics YOLO", "ultralytics", None, True),
        T("TorchVision", "pytorch", "EE4C2C"),
    ], "object detection · image classification · segmentation · image processing · OCR · multimodal vision"),
]

ENG = [
    ("Languages", [
        T("Python", "python", "3776AB", True), T("C++", "cplusplus", "00599C", True),
        T("JavaScript", "javascript", "F7DF1E", True), T("TypeScript", "typescript", "3178C6"),
        T("SQL"), T("Bash", "gnubash", "4EAA25"),
    ], None),
    ("MLOps & LLMOps", [
        T("MLflow", "mlflow", "0194E2"), T("Weights & Biases", "weightsandbiases", "FFBE00"),
        T("DVC", "dvc", "13ADC7"), T("ONNX", "onnx", "005CED"), T("TensorRT", "nvidia", "76B900"),
        T("BentoML", "bentoml"), T("Docker", "docker", "2496ED", True), T("Kubernetes", "kubernetes", "326CE5"),
        T("GitHub Actions", "githubactions", "2088FF", True),
    ], "experiment tracking · model serving · model monitoring · evaluation · CI/CD"),
    ("Backend & APIs", [
        T("FastAPI", "fastapi", "009688"), T("Flask", "flask", "3BABC3"), T("Django", "django", "44B78B"),
        T("Node.js", "nodedotjs", "5FA04E", True), T("Express", "express", None, True),
        T("MongoDB", "mongodb", "47A248", True), T("PostgreSQL", "postgresql", "4169E1"),
        T("MySQL", "mysql", "4479A1"), T("Redis", "redis", "FF4438"), T("JWT", "jsonwebtokens", None, True),
    ], "REST APIs · authentication & RBAC · API integration · backend architecture"),
    ("Data", [
        T("Apache Spark", "apachespark", "E25A1C"), T("Apache Kafka", "apachekafka"),
        T("Apache Airflow", "apacheairflow", "017CEE"), T("Matplotlib", core=True), T("Plotly", "plotly", "7A76FF"),
    ], "exploratory data analysis · preprocessing · statistical modelling · data pipelines · visualization"),
    ("Cloud & infrastructure", [
        T("AWS"), T("Google Cloud", "googlecloud", "4285F4"), T("Azure"),
        T("Linux", "linux", "FCC624"), T("NVIDIA GPUs", "nvidia", "76B900"),
    ], "cloud AI services · GPU computing · containers"),
    ("Tools", [
        T("Jupyter", "jupyter", "F37626", True), T("Google Colab", "googlecolab", "F9AB00", True),
        T("Git", "git", "F03C2E", True), T("GitHub", "github", None, True), T("VS Code"), T("Antigravity"),
        T("Postman", "postman", "FF6C37"), T("Conda", "anaconda", "44A833"),
    ], "virtual environments"),
    ("Software engineering", [], "C++ · CAD software · computational geometry · topology · "
                                 "debugging large existing codebases"),
]


def esc(label):  # shields static-badge path escaping
    return quote(label.replace("-", "--").replace("_", "__"), safe="")


def badge(label, slug, hexcol, core):
    url = f"https://img.shields.io/badge/{esc(label)}-{CORE_BG if core else ECO_BG}?style=flat-square"
    if slug:
        url += f"&logo={slug}&logoColor={hexcol or LIGHT}"
    return f'<img src="{url}" alt="{label}">'


def table(groups):
    rows = []
    for name, items, concepts in groups:
        cell = " ".join(badge(*it) for it in items)
        if concepts:
            cell += ("<br>" if items else "") + f"<sub>{concepts}</sub>"
        rows.append(f'<tr>\n<td width="22%" valign="top"><b>{name}</b></td>\n<td>{cell}</td>\n</tr>')
    return "<table>\n" + "\n".join(rows) + "\n</table>"


if __name__ == "__main__":
    print("<!-- AI_TABLE -->")
    print(table(AI))
    print("<!-- ENG_TABLE -->")
    print(table(ENG))
