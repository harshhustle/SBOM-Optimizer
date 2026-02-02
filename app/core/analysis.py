import os
import ast
import json
import re
from typing import List, Dict, Set, Any
from pathlib import Path

class DependencyAnalyzer:
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.manifest_files = {
            "python": ["requirements.txt", "pyproject.toml"],
            "javascript": ["package.json"],
            "java": ["pom.xml", "build.gradle"]
        }

    def detect_languages(self) -> List[str]:
        detected = []
        for lang, files in self.manifest_files.items():
            for f in files:
                if (self.repo_path / f).exists():
                    detected.append(lang)
                    break
        return detected

    def analyze(self) -> Dict[str, Any]:
        languages = self.detect_languages()
        results = {
            "languages": languages,
            "dependencies": [],
            "unused": [],
            "stats": {"total": 0, "unused": 0}
        }

        if "python" in languages:
            py_results = self._analyze_python()
            results["dependencies"].extend(py_results.get("dependencies", []))
            results["unused"].extend(py_results.get("unused", []))
        
        if "javascript" in languages:
            js_results = self._analyze_javascript()
            results["dependencies"].extend(js_results.get("dependencies", []))
            results["unused"].extend(js_results.get("unused", []))

        # Update stats
        results["stats"]["total"] = len(results["dependencies"])
        results["stats"]["unused"] = len(results["unused"])
        
        return results

    def _analyze_python(self) -> Dict[str, Any]:
        req_file = self.repo_path / "requirements.txt"
        if not req_file.exists():
            return {}

        # 1. Parse requirements.txt
        declared_deps = set()
        with open(req_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    # Basic parsing, split by ==, >=, etc.
                    pkg = re.split(r'[=<>!]', line)[0].strip().lower()
                    if pkg:
                        declared_deps.add(pkg)

        # 2. Scan for imports in .py files
        used_imports = set()
        for root, _, files in os.walk(self.repo_path):
            for file in files:
                if file.endswith(".py"):
                    try:
                        with open(os.path.join(root, file), "r", encoding='utf-8', errors='ignore') as f:
                            tree = ast.parse(f.read())
                            for node in ast.walk(tree):
                                if isinstance(node, ast.Import):
                                    for alias in node.names:
                                        used_imports.add(alias.name.split('.')[0].lower())
                                elif isinstance(node, ast.ImportFrom):
                                    if node.module:
                                        used_imports.add(node.module.split('.')[0].lower())
                    except Exception as e:
                        print(f"Error parsing {file}: {e}")

        # 3. Compare (Naive comparison - exact match)
        # Note: mapping pypi package names to import names is hard (e.g. pyyaml -> yaml). 
        # For prototype, we assume 1:1 or common mappings.
        
        unused = []
        dependencies = []
        
        for dep in declared_deps:
            is_used = dep in used_imports
            # Basic heuristics for mismatch
            if dep.replace('-', '_') in used_imports:
                is_used = True
            if dep.startswith("python-") and dep[7:] in used_imports:
                is_used = True
                
            status = "active" if is_used else "unused"
            dep_obj = {"name": dep, "version": "latest", "type": "python", "status": status}
            dependencies.append(dep_obj)
            if status == "unused":
                unused.append(dep_obj)

        return {"dependencies": dependencies, "unused": unused}

    def _analyze_javascript(self) -> Dict[str, Any]:
        pkg_file = self.repo_path / "package.json"
        if not pkg_file.exists():
            return {}

        try:
            with open(pkg_file, 'r') as f:
                data = json.load(f)
                
            deps = data.get("dependencies", {})
            dev_deps = data.get("devDependencies", {})
            all_deps = {**deps, **dev_deps}
            
            declared_keys = set(all_deps.keys())
            used_imports = set()

            # Scan .js, .ts, .jsx, .tsx
            extensions = ('.js', '.ts', '.jsx', '.tsx')
            
            # Regex for require() and import from
            # import ... from 'pkg'
            # require('pkg')
            import_pattern = re.compile(r"""(?:import\s+.*\s+from\s+['"]([^'"]+)['"])|(?:require\s*\(\s*['"]([^'"]+)['"]\s*\))""")

            for root, _, files in os.walk(self.repo_path):
                if 'node_modules' in root:
                    continue
                for file in files:
                    if file.endswith(extensions):
                        with open(os.path.join(root, file), 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            matches = import_pattern.findall(content)
                            for match in matches:
                                # match is tuple ('pkg', '') or ('', 'pkg')
                                pkg = match[0] or match[1]
                                if pkg.startswith('.'): continue # Local import
                                if pkg.startswith('/'): continue # Absolute import
                                # Handle scoped packages @org/pkg
                                parts = pkg.split('/')
                                if pkg.startswith('@'):
                                    clean_pkg = "/".join(parts[:2])
                                else:
                                    clean_pkg = parts[0]
                                used_imports.add(clean_pkg)

            unused = []
            dependencies = []

            for dep, ver in all_deps.items():
                is_used = dep in used_imports
                # @types/ are dev dependencies that might not be imported directly in code but used by TS
                if dep.startswith("@types/"):
                    is_used = True # Assume used for now
                
                status = "active" if is_used else "unused"
                dep_obj = {"name": dep, "version": ver, "type": "javascript", "status": status}
                dependencies.append(dep_obj)
                if status == "unused":
                    unused.append(dep_obj)
            
            return {"dependencies": dependencies, "unused": unused}

        except Exception as e:
            print(f"Error analyzing JS: {e}")
            return {}
