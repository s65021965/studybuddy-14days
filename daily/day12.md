# Day 12: My first n8n workflow

## What I built
Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain (Gemini)

![n8n canvas](day12-canvas.png)

## In my own words
- **Trigger:** the node that starts the workflow. Mine is a manual click.
- **Node:** one step that takes input, does one job and passes output on.
- **JSON item:** one record moving between nodes, like a row in a table.
- **Expression:** `{{ }}` code that pulls a live value instead of typing it.

## One problem I hit and how I fixed it
Gemini showed a credentials error. I added my API key, picked a model and re-ran it.

## Python vs n8n
In Python I write the chain in code; in n8n I can see data move node by node.