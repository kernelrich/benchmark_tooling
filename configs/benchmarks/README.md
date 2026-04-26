# configs/benchmarks

Benchmark configuration files live here.

Use YAML or JSON to define scenarios, datasets, metrics, and run parameters.

## Example structure

```yaml
name: my_benchmark
dataset: datasets/my_dataset
metrics:
  - exact_match
  - f1
max_steps: 10
```
