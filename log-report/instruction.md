An Apache-style access log is at `/app/access.log`. Analyze the traffic and write a JSON summary to `/app/report.json`.

1. Use `/app/access.log` (Apache combined log format) as the only input.
2. Write `/app/report.json` with exactly these keys: `total_requests`, `unique_ips`, `top_path`.
3. Set `total_requests` to the number of non-empty lines in the log.
4. Set `unique_ips` to the count of distinct client IP addresses (the first field on each line).
5. Set `top_path` to the request path that appears most often; if several paths tie, choose the one that first reaches the winning count when scanning the log from top to bottom.
