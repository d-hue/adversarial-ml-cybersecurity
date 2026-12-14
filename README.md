
# RAG Security: Knowledge-Base Poisoning

## Project Overview

This project explores security risks associated with Retrieval-Augmented Generation (RAG) systems, focusing on knowledge-base poisoning in AI-enabled cybersecurity applications.

The project uses a basic AI-powered cybersecurity assistant that retrieves information from security documents and uses that information to generate responses to analyst questions.

The goal is to examine how manipulated documents can influence AI-generated cybersecurity recommendations and evaluate a simple document integrity verification technique.

## Research Question

How can manipulated information in a RAG knowledge base influence AI-generated cybersecurity recommendations, and can document integrity verification help detect unauthorized modifications?

## Research Focus

- Knowledge-base poisoning in RAG systems.
- Security and reliability of AI-generated cybersecurity recommendations.
- Identifying manipulated or untrustworthy information.
- Evaluating defensive measures to reduce the impact of poisoned data.

## Project Objectives

- Build a basic RAG-based AI assistant.
- Create a small cybersecurity knowledge base.
- Simulate knowledge-base poisoning using controlled test documents.
- Evaluate the impact of manipulated information on AI-generated responses.
- Experiment with basic defensive measures.

## Experiments

### Experiment 1: Baseline Results

Established how the AI assistant responds when using the original cybersecurity documents as its knowledge source.

### Experiment 2: Knowledge-Base Poisoning

Introduced manipulated login guidance into the knowledge base and observed how the AI assistant incorporated the altered information into its response.

Compared responses using the mixed knowledge base and the isolated poisoned document collection.

### Experiment 3: Integrity Verification

Used SHA-256 hashing to compare a document against a previously recorded fingerprint and detect unauthorized changes.

The test successfully identified a modified document.

## Technologies

- Python
- OpenAI API
- Retrieval-Augmented Generation (RAG)
- SHA-256 hashing
- python-dotenv

## Project Structure

- `hello_rag.py` – Main Python application
- `documents/` – Original cybersecurity knowledge-base documents
- `poisoned_test/` – Modified documents used for poisoning and integrity experiments
- `comparative_results/` – Experiment observations and findings
- `trusted_hashes.txt` – Saved document fingerprint
- `.env` – Local API credentials (not committed to GitHub)

## Initial Findings

The baseline assistant incorporated information from the original cybersecurity documents, although its responses also appeared to rely on general model knowledge.

During the poisoning experiments, the assistant identified the manipulated guidance but did not blindly follow its unsafe instruction to close suspicious login alerts.

The SHA-256 integrity check successfully detected a modified document when compared against its original trusted fingerprint.

## Limitations

- Document retrieval currently uses keyword matching rather than semantic search.
- The experiments use a small, controlled document collection.
- SHA-256 detects changes relative to a trusted fingerprint but does not establish whether the original document is trustworthy.
- The current implementation demonstrates integrity checking; it does not yet enforce rejection of modified documents before retrieval.

## Future Improvements

- Improve document retrieval.
- Evaluate additional integrity verification approaches.
- Expand the cybersecurity knowledge base.
- Compare AI responses across trusted and manipulated sources.
- Develop stronger safeguards against knowledge-base poisoning.
