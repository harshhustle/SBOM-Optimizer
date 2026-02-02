# SBOM Optimizer

**SBOM Optimizer** is a powerful, lightweight tool designed to enhance the security and efficiency of your software supply chain. It analyzes Git repositories to identify unused dependencies, detect End-of-Life (EOL) packages, and generate optimized Software Bill of Materials.

## 🚀 Key Features
- **Unused Dependency Detection**: Identifies packages declared in your manifest (e.g., `requirements.txt`, `package.json`) that are not actually being used in your source code.
- **Multi-Language Support**:
  - **Python**: Static analysis of imports against requirements.
  - **JavaScript**: Scanning for `import` and `require` statements.
  - **Java**: Analysis of `pom.xml` and source code.
- **Deep Scan Engine**: Clones repositories and performs language-aware static code analysis.
- **Dynamic Dashboard**: A premium, "developer-first" interface powered by FastAPI and HTMX.

## 🛠️ Architecture
- **Backend**: FastAPI (Python)
- **Frontend**: Jinja2 + HTMX + Tailwind CSS (Lightweight & Reactive)
- **Analysis**: Custom Python-based static analysis engine.
- **Git Operations**: Leveraging GitPython for efficient repository handling.

## 📋 Prerequisites
Before running the application, ensure you have the following installed:
- **Python 3.8+**
- **Git** (available in your system PATH)
- **pip** (Python package installer)

## 🏁 Quick Start

### Installation
1. Clone this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App
Start the development server:
```bash
uvicorn app.main:app --reload
```
Navigate to `http://127.0.0.1:8000` in your browser.

## 📝 How it Works
1. **Connect**: Provide a Git repository URL.
2. **Scan**: The engine clones the metadata and performs static analysis.
3. **Review**: View the breakdown of active vs. unused packages.
4. **Optimize**: Export a cleaned version of your dependency manifest.

---
Built with ❤️ for secure software development.
