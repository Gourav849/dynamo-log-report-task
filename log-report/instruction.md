Inspect the access log at /app/access.log and write the requested report to /app/report.json.
The report must be a JSON object with exactly these keys: total_requests, unique_ips, and top_path.

1. Create /app/report.json at the exact path shown above.
2. Set total_requests to the number of log lines that represent requests.
3. Set unique_ips to the number of distinct client IP addresses and set top_path to the most frequently requested path.
