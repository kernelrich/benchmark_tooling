# configs/datasets

Dataset configuration files live here.

Track dataset version, source, splits, and preprocessing settings.

## Example structure

```yaml
name: my_dataset
version: "1.0"
source: https://example.com/dataset.zip
splits:
  train: data/train.jsonl
  test: data/test.jsonl
```
