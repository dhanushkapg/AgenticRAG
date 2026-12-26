# Agentic RAG with Pydantic AI

A small agent that answers questions from a folder of text files. Instead of a vector database, the model gets a search tool and decides for itself what to look for.

## How it works

1. `knowledge_path.py` lists the `.txt` files in a local `knowledge/` folder and searches them line by line, ignoring case.
2. `agentic.py` creates a Pydantic AI agent (`gpt-5-nano`) and registers `search_files` as a tool.
3. The agent picks a search pattern, reads the matching lines and writes an answer. If nothing matches, it says so.
4. The script prints the answer and the API usage for the run.

## Setup

```bash
pip install pydantic-ai python-dotenv
```

Create a `.env` file:

```
OPENAI_API_KEY=your-key
```

Add a `knowledge/` folder next to the scripts with your own `.txt` files (it is not included in this repo), change the `question` in `agentic.py`, then run:

```bash
python agentic.py
```

## Limitations

- Search is plain substring matching, so it misses synonyms and rephrased wording.
- The instructions mention `get_knowledge_files`, but only `search_files` is registered as a tool at the moment.
