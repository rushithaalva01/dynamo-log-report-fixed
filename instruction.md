The file `/app/access.log` contains an Apache-style HTTP access log, one request
per line, in the common log format:

    <client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>

Analyze the log and write a JSON summary report to `/app/report.json`.

## Success criteria

1. `/app/report.json` exists and parses as a single valid JSON object.
2. The object contains exactly three keys: `total_requests`, `unique_ips`, and
   `top_path` - no others.
3. `total_requests` is an integer equal to the total number of request lines in
   `/app/access.log`.
4. `unique_ips` is an integer equal to the number of distinct client IP
   addresses in `/app/access.log`.
5. `top_path` is a string equal to the request path that appears most
   frequently in `/app/access.log`, including the leading slash
   (e.g. `/index.html`).
