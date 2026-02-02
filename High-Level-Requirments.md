# Software Requirements Specification (SRS): SBOM Optimizer

---

## 1. Introduction

The **SBOM Optimizer** is a web-based tool designed to enhance the accuracy and security of Software Bill of Materials (SBOM) for Git repositories. Modern software development often leads to "dependency bloat," where unused or deprecated packages persist in the codebase. This tool will analyze source code against declared dependencies to prune unnecessary components and provide lifecycle intelligence for the remaining packages.

---

## 2. Product Scope

The tool will support multi-language environments (Java, Python, JavaScript, Go, etc.) and integrate directly with Git providers. Its primary functions are:

* **Dependency Analysis:** Identifying "dead" or unused dependencies.
* **SBOM Pruning:** Generating an optimized, lean version of the SBOM.
* **Lifecycle Management:** Reporting on End-of-Life (EOL) status and suggesting modern alternatives.

---

## 3. Functional Requirements

### 3.1 Repository Integration & Analysis

* **Git Connectivity:** Users must be able to link repositories via URL or OAuth (GitHub, GitLab, Bitbucket).
* **Language Auto-Detection:** The system must automatically detect the primary and secondary programming languages used in the repository.
* **Static Code Analysis:** The tool shall scan the source code (e.g., `import` statements in Java or Python) to map active usage against the dependency manifest (e.g., `pom.xml`, `package.json`).

### 3.2 SBOM Optimization

* **Unused Package Detection:** Identify packages declared in the build file that are not referenced or utilized in the source code.
* **Optimization Engine:** Provide a "Cleaned SBOM" output that removes identified bloat while maintaining the structural integrity of the project.
* **Conflict Checking:** Ensure that removing a package does not break transitive dependencies required by active packages.

### 3.3 Lifecycle & Vulnerability Reporting

* **EOL Tracking:** Identify packages that have reached End-of-Life or have a scheduled EOL date within the next 12 months.
* **Alternative Recommendations:** For EOL or deprecated packages, the system shall suggest stable, widely-adopted alternatives or newer versions.
* **Risk Scoring:** Provide a summary report highlighting the security and maintenance risk of the current dependency tree.

---

## 4. Technical Requirements

| Feature | Specification |
| --- | --- |
| **Supported Languages** | Java (Maven/Gradle), JavaScript (NPM/Yarn), Python (Pip), Go, Ruby. |
| **Output Formats** | CycloneDX, SPDX (JSON/XML). |
| **Analysis Method** | Static Application Security Testing (SAST) style scanning. |
| **Deployment** | Cloud-native web application (Containerized). |

---

---

## 5. Success Metrics

* **Accuracy:** 99% accuracy in identifying unused direct dependencies.
* **Efficiency:** Significant reduction in the SBOM size (target 15-20% for mature projects).
* **Actionability:** 100% of EOL packages flagged with at least one recommended alternative.

---
## 6. User Interface & User Experience (UI/UX)

The **SBOM Optimizer** will feature a clean, professional "Developer-First" aesthetic—prioritizing data density and clarity. The design should utilize a dark/light mode toggle (deafult dark) with a high-contrast color palette (e.g., Emerald for optimized stats, Amber for EOL warnings, and Slate for code views).

### 6.1 Key Layout Components

* **The Hero Dashboard:** A high-level overview using "Donut" charts to show dependency health and "Value Tiles" showing the number of packages removed.
* **The "Diff" Explorer:** A split-pane view. The left side shows the original manifest; the right shows the optimized version with "red-line" strikes through removed packages.
* **Risk Heatmap:** A color-coded list (Red/Orange/Yellow) identifying packages based on their proximity to End-of-Life.

---

## 7. User Flow

The user journey is designed to be frictionless, moving from repository connection to a clean SBOM in four primary steps.

### Step 1: Authentication & Onboarding

1. **Login:** User signs in via SSO (GitHub/GitLab/Okta).
2. **The Hero Dashboard** User lands on Hero dashboard - A high-level overview using "Donut" charts to show dependency health and "Value Tiles" showing the number of packages removed.
3. **Settings** User is presented with multiple tabs to configure the application. User can add/edit user profile settings(Name, Email, etc), Add Gitlab/Github/Bitbucket connection with personal access token.
4. **Repo Page** User is presented with a list of analyzed repositories and their last scan status. User can add a new repository by clicking on the "Add Repository" button. User can click on analyse button against any repository to start the analysis.
5. **Add Repository Modal** User is presented with a modal with a form to add a new repository. User can select the repository from a dropdown list and provide the branch name.


### Step 2: The "Deep Scan" (Internal Processing)

1. **Analysis Phase:** The tool clones the metadata, parses the manifest (e.g., `pom.xml`), and performs static analysis on the source code.
2. **Cross-Referencing:** The engine compares imports against the manifest and queries a global database for EOL dates and package alternatives.

### Step 3: Optimization Review

1. **Interactive Summary:** The user sees a "Savings Report" (e.g., *"We found 42 unused packages. Total SBOM size reduced by 30%"*).
2. **Manual Override:** The user can browse the "Unused" list and uncheck any package they wish to keep (e.g., dynamic dependencies loaded via reflection that static analysis might miss).
3. **Lifecycle Insights:** User clicks on an "EOL Warning" to see a pop-up suggesting: *"Package X is EOL. Switch to Package Y (v2.4) - 95% compatibility."*

### Step 4: Export & Implementation

1. **Download:** User downloads the optimized pom.xml or package.json or requirements.txt etc.
2. **Reporting:** Generate a PDF "Compliance Readiness Report" for stakeholders.

---

## 8. Visual Sitemap

| Page | Primary Purpose |
| --- | --- |
| **Workspace** | List of all connected projects and their last scan status. |
| **Scan Results** | Detailed breakdown of active vs. inactive dependencies. |
| **Advisory Hub** | Dedicated list of EOL packages and migration paths. |
| **Settings** | API key management and notification preferences (e.g., "Alert me when a package hits EOL"). |

---
