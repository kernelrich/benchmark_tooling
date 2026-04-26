# configs/agents

Agent configuration files live here.

Use these files to describe adapter type, model settings, tool access, and runtime parameters.

## Example structure

```yaml
name: my_agent
kind: openai_chat
config:
  model: gpt-4o
  temperature: 0.0
  max_tokens: 1024
```
