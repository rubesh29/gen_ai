# 🏛️ The Grand LLM Council

A distributed multi-model evaluation and consensus framework built with Streamlit. This application allows users to query multiple decentralized language models running concurrently across local network nodes, aggregate their responses, and synthesize an authoritative final verdict through a lead "Chairman" model.

---

## 🚀 Key Features

* **⚡ Concurrent Threading:** Utilizes Python's `ThreadPoolExecutor` to dispatch parallel HTTP requests to diverse decentralized network nodes simultaneously, minimizing wait times.
* **🏛️ Chairman Synthesis:** Automatically filters valid responses from council members and packages them into a structured prompt for a lead LLM (Mistral via Ollama) to evaluate, select a winner, and generate a synthesized conclusion.
* **🖥️ Interactive Streamlit Dashboard:** Features dedicated tabs for individual council member outputs, real-time connection status alerts, and clean visual staging.
* **🔌 Flexible Node Configuration:** Easily configurable JSON/dictionary mapping to connect custom local endpoints, custom Python APIs, or third-party inference instances across a private network.

---

## 🛠️ Technical Architecture

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Frontend UI** | Streamlit | Responsive web application interface for managing queries and viewing multi-agent outputs. |
| **Chairman Model** | Ollama (Mistral) | Centralized local model responsible for final evaluation and answer synthesis. |
| **Network & Concurrency** | Python `requests` & `ThreadPoolExecutor` | Manages parallel asynchronous HTTP communication across distributed IPs. |
| **Data Interchange** | JSON | Standardized payload format for transmitting prompts and responses across nodes. |

---

## 📂 Repository Structure

```text
├── app.py                # Main application script (Streamlit UI + Council workflow)
├── requirements.txt      # Python project dependencies
└── README.md             # Project documentation
