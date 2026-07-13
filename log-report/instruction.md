<!-- There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed. -->

There is an Apache server style file named "access.log" at `/app/access.log`. Parse it and write a summary report to `/app/report.json` of JSON type.

## These are the things required in the output

The `/app/report.json` must contain a single JSON object with exactly these
three keys:

1. `total_requests` - the total number of non-blank lines in `/app/access.log` - it has to be of type integer

2. `unique_ips` - the number of distinct client IP addresses (this will be the first whitespace-seperated field in each of the lines). unique_ip should also be of type integer.

3. `top_path` - the request path that appears most often across all requests, e.g. `/index.html` in the line `"GET /index.html HTTP/1.1"`.

## criteria for a successful parsing

1. `/app/report.json` exists and is valid JSON.
2. `/app/report.json` is not an empty file
3. `total_requests` equals the number of non-blank lines in `/app/access.log` file.
4. `unique_ips` equals the number of distinct client IPs in `/app/access.log` file.
5. `top_path` equals the most frequently requested path in `/app/access.log` file.
