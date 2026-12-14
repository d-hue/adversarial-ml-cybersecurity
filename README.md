
# RAG Security: Knowledge-Base Poisoning

## Project Overview

This project explores security risks associated with Retrieval-Augmented Generation (RAG) systems, focusing on knowledge-base poisoning in AI-enabled cybersecurity applications.

A basic AI-powered cybersecurity assistant retrieves information from a collection of security documents and uses that information to generate responses to analyst questions.

The project examines how manipulated documents can influence AI-generated cybersecurity recommendations and explores a simple integrity verification technique.

## Research Question

How can manipulated information in a RAG knowledge base influence AI-generated cybersecurity recommendations, and can document integrity verification help detect unauthorized modifications?

## Experiments

### Experiment 1: Baseline Results
Established how the AI assistant responds when using the original cybersecurity documents as its knowledge source.

### Experiment 2: Knowledge-Base Poisoning
Introduced manipulated login guidance into the knowledge base and observed how the AI assistant incorporated the altered information into its response.

### Experiment 3: Integrity Verification
Used SHA-256 hashing to compare a document against a previously recorded fingerprint and detect unauthorized changes.

## Technologies

- Python
- OpenAI API
- Retrieval-Augmented Generation (RAG)
- SHA-256 hashing
- python-dotenv

## Project Structure

- `hello_rag.py` – Main Python application
- `documents/` – Original cybersecurity knowledge-base documents
- `poisoned_test/` – Modified documents used for poisoning experiments
- `comparative_results/` – Experiment observations and findings
- `trusted_hashes.txt` – Saved document fingerprint
- `.env` – Local API credentials (not committed to GitHub)

## Limitations

- Document retrieval currently uses keyword matching rather than semantic search.
- The experiments use a small, controlled document collection.
- SHA-256 detects changes relative to a trusted fingerprint but does not establish whether the original document is trustworthy.
- The current implementation demonstrates integrity checking; it does not yet enforce document rejection before retrieval.

## Future Improvements

- Improve document retrieval.
- Evaluate additional integrity verification approaches.
- Expand the cybersecurity knowledge base.
- Compare AI responses across trusted and manipulated sources.
