# metrics

Metric definitions, scoring helpers, and aggregation logic belong here.

Place standalone metric implementations in this directory when they are too complex to live in
`src/benchmark_tooling/metrics.py`. Each metric should be independently testable and return a
scalar or dictionary of scalar values.
