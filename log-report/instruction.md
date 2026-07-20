1. Read /app/access.log and count every request line.
2. Count the number of distinct client IP addresses in the log.
3. Find the path that appears most often in the requests.
4. Write a JSON object to /app/report.json with exactly these keys: total_requests, unique_ips, and top_path.
5. The JSON must be valid and the values must match the input log exactly.
