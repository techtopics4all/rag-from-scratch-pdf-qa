#!/bin/bash
# Runs every step that needs the language model, and prints each command before its output.
# Usage (from the project folder, with the venv active and Ollama running):
#   bash tests/model_runs.sh > model_runs.txt 2>&1
run() { echo "\$ $*"; "$@"; echo; }

run ollama --version
run ollama pull llama3.2:3b
run ollama list
run python data/make_sample_pdf.py
run python ingest.py data/handbook.pdf
run python -m rag.llm
run python -m rag.qa "How many vacation days do I get?"
run python -m rag.qa "Can I work from Spain for a few weeks?"
run python -m rag.qa "What is the dress code?"

echo "=== starting the web app ==="
uvicorn app:app --port 8000 > /tmp/uvicorn_model_runs.log 2>&1 &
SERVER=$!
sleep 8
run curl -s -F "file=@data/handbook.pdf" localhost:8000/upload
for q in "How many vacation days do I get?" \
         "I'm going to London for work. How much can I spend on a hotel and on meals?" \
         "Do I need a doctor's note when I'm sick?"; do
  echo "\$ curl -s localhost:8000/ask -H \"Content-Type: application/json\" -d '{\"question\": \"$q\"}'"
  curl -s localhost:8000/ask -H "Content-Type: application/json" -d "{\"question\": \"$q\"}"
  echo; echo
done
kill $SERVER
echo "=== server log ==="
cat /tmp/uvicorn_model_runs.log
echo "=== done ==="
