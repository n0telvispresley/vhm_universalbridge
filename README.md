# VHM Universal Bridge 🌉
**Speak logic. Output standard code. Bridge any hardware.**

[![Status: MVP Prototype](https://img.shields.io/badge/Status-MVP_Prototype-blue.svg)]()
[![Built by: VHM Corp](https://img.shields.io/badge/Built_by-VHM_Corp-black.svg)]()

Industrial automation is currently heavily fragmented by proprietary walled gardens. Engineering teams lose countless hours manually translating logic between platforms (Siemens, Rockwell, Beckhoff) and configuring complex simulator integration routings (Factory I/O, Ignition). 

**VHM Universal Bridge** is an AI-powered industrial copilot designed to eliminate this friction. By translating natural language directly into standard IEC 61131-3 code and generating dynamic, platform-specific integration playbooks, we reduce hardware bridging workflows from hours to seconds.

---

## 🚀 Core Value Proposition

*   **Natural Language to Logic:** Generates strict, compile-ready IEC 61131-3 Structured Text from plain English prompts.
*   **Agnostic Hardware Routing:** Seamlessly maps I/O architectures between major PLCs and SCADA/physics simulators.
*   **Dynamic Playbooks:** Outputs exact, step-by-step UI navigation instructions for connecting disparate systems (e.g., routing S7-PLCSIM through Factory I/O drivers).
*   **Architecture Validation:** Automatically detects and rejects incompatible software combinations (e.g., native CoDeSys SoftMotion to TIA Portal).

## 🧪 About This MVP

This repository contains the **Phase 1 Proof of Concept (PoC)**. It utilizes a Mock RAG (Retrieval-Augmented Generation) engine to demonstrate the UI/UX, workflow, and output formatting of the Universal Bridge copilot without requiring heavy local LLM compute. 

### Supported MVP Test Scenarios
To test the environment, use the provided test credentials and enter one of the following validated prompts:
1. `Build a single stage latching circuit for a motor`
2. `Design a water tank level control system`
3. `Create logic for a 3-stage conveyor belt`

---

## ⚙️ Running the Demo Locally

**Prerequisites:** Python 3.10+

1. **Clone the repository**
   ```bash
   git clone [https://github.com/yourusername/vhm-universal-bridge-mvp.git](https://github.com/yourusername/vhm-universal-bridge-mvp.git)
   cd vhm-universal-bridge-mvp