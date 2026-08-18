from server import stats, logger

NAV = """
<nav>
  <a href="/">Home</a> |
  <a href="/dashboard">Dashboard</a> |
  <a href="/history">Command History</a> |
  <a href="/statistics">Statistics</a> |
  <a href="/search">Search</a> |
  <a href="/download">Download Log</a>
</nav>
<hr>
"""

STYLE = """
<style>
  body { font-family: Arial, sans-serif; margin: 40px; background:#f7f8fa; color:#222; }
  nav a { margin-right: 8px; text-decoration:none; color:#2563eb; font-weight:bold; }
  table { border-collapse: collapse; width: 100%; margin-top: 15px; }
  th, td { border: 1px solid #ccc; padding: 8px 10px; text-align: left; font-size: 14px; }
  th { background:#2563eb; color:white; }
  tr:nth-child(even) { background:#eef1f6; }
  h1 { color:#1e3a8a; }
  .card { display:inline-block; background:white; border-radius:8px; padding:20px 30px;
          margin:10px; box-shadow:0 1px 4px rgba(0,0,0,0.15); min-width:180px; }
  .card h3 { margin:0 0 8px 0; font-size:14px; color:#555; }
  .card p { margin:0; font-size:22px; font-weight:bold; color:#1e3a8a; }
  form input, form select { padding:6px; margin-right:10px; }
  form button { padding:6px 14px; background:#2563eb; color:white; border:none; border-radius:4px; }
</style>
"""


def _page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>{title}</title>{STYLE}</head>
<body>
<h1>{title}</h1>
{NAV}
{body}
</body>
</html>"""


def home_page(config: dict) -> str:
    members_rows = "".join(
        f"<tr><td>{m['name']}</td><td>{m['id']}</td><td>{m['section']}</td></tr>"
        for m in config.get("team_members", [])
    )
    body = f"""
    <div class="card"><h3>Team Number</h3><p>{config.get('team_number', 'N/A')}</p></div>
    <h2>Team Members</h2>
    <table>
      <tr><th>Name</th><th>Student ID</th><th>Section</th></tr>
      {members_rows}
    </table>
    <h2>About This Course</h2>
    <p>ENCS3320 - Computer Networks (Birzeit University). This project implements a
    Network Diagnostic System using TCP socket programming: a multi-threaded TCP server
    that executes networking diagnostic commands (ping, traceroute, nslookup, etc.),
    a TCP client with an interactive menu, and this HTTP web interface built directly
    on top of raw sockets to monitor server activity.</p>
    """
    return _page("Network Diagnostic System - Home", body)


def dashboard_page() -> str:
    s = stats.get_snapshot()
    body = f"""
    <div class="card"><h3>Executed Commands</h3><p>{s['total_commands']}</p></div>
    <div class="card"><h3>Connected Clients</h3><p>{s['active_clients']}</p></div>
    <div class="card"><h3>Last Execution</h3><p>{s['last_execution_time'] or '—'}</p></div>
    <div class="card"><h3>Server Uptime</h3><p>{stats.format_uptime(s['uptime_seconds'])}</p></div>
    """
    return _page("Dashboard", body)


def history_page() -> str:
    entries = logger.read_all_logs()
    rows = "".join(
        f"<tr><td>{e['timestamp']}</td><td>{e['client_ip']}</td><td>{e['command']}</td>"
        f"<td>{e['params']}</td><td>{e['exec_time']}s</td><td>{e['status']}</td></tr>"
        for e in reversed(entries)
    )
    body = f"""
    <table>
      <tr><th>Time</th><th>Client IP</th><th>Command</th><th>Parameter</th><th>Execution Time</th><th>Status</th></tr>
      {rows if rows else '<tr><td colspan="6">No commands executed yet.</td></tr>'}
    </table>
    """
    return _page("Command History", body)


def statistics_page() -> str:
    s = stats.get_snapshot()
    body = f"""
    <div class="card"><h3>Most Frequent Command</h3><p>{s['most_frequent_command']}</p></div>
    <div class="card"><h3>Average Execution Time</h3><p>{s['average_exec_time']}s</p></div>
    <div class="card"><h3>Successful Requests</h3><p>{s['successful_requests']}</p></div>
    <div class="card"><h3>Failed Requests</h3><p>{s['failed_requests']}</p></div>
    """
    return _page("Statistics", body)


def search_page(query_params: dict) -> str:
    entries = logger.read_all_logs()

    cmd_filter = (query_params.get("command") or "").upper().strip()
    host_filter = (query_params.get("hostname") or "").lower().strip()
    ip_filter = (query_params.get("client_ip") or "").strip()

    filtered = []
    for e in entries:
        if cmd_filter and cmd_filter not in e["command"].upper():
            continue
        if host_filter and host_filter not in str(e["params"]).lower():
            continue
        if ip_filter and ip_filter not in e["client_ip"]:
            continue
        filtered.append(e)

    rows = "".join(
        f"<tr><td>{e['timestamp']}</td><td>{e['client_ip']}</td><td>{e['command']}</td>"
        f"<td>{e['params']}</td><td>{e['exec_time']}s</td><td>{e['status']}</td></tr>"
        for e in reversed(filtered)
    )

    body = f"""
    <form method="GET" action="/search">
      <input type="text" name="command" placeholder="Command (e.g. PING)" value="{query_params.get('command','')}">
      <input type="text" name="hostname" placeholder="Hostname" value="{query_params.get('hostname','')}">
      <input type="text" name="client_ip" placeholder="Client IP" value="{query_params.get('client_ip','')}">
      <button type="submit">Search</button>
    </form>
    <table>
      <tr><th>Time</th><th>Client IP</th><th>Command</th><th>Parameter</th><th>Execution Time</th><th>Status</th></tr>
      {rows if rows else '<tr><td colspan="6">No matching results.</td></tr>'}
    </table>
    """
    return _page("Search Command History", body)


def error_page(code: int, message: str) -> str:
    body = f"<h2>{code} - {message}</h2><p><a href='/'>Return Home</a></p>"
    return _page(f"Error {code}", body)