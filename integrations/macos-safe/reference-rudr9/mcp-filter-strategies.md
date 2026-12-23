# MCP Tool Filtering Strategies (Hermes Official)

Hermes registers every tool a server exposes unless you filter. Unfiltered servers can add substantial tool context and latency.

## Strategy ranking

### 1. Whitelist (`tools.include`) — preferred

Only named tools are registered. Best for GitHub, Stripe, and any server with destructive or noisy tools.

```yaml
mcp_servers:
  github:
    enabled: true
    tools:
      include: [list_issues, create_issue, update_issue, search_code, list_pull_requests, get_pull_request, create_pull_request]
      resources: false
      prompts: false
```

### 2. Blacklist (`tools.exclude`) + globs

Use when most tools are safe and only a few should be removed.

```yaml
tools:
  exclude: [delete_customer, refund_payment, "*_dns_*"]
```

### 3. Disable utility wrappers

Turn off resources and prompts unless needed:

```yaml
tools:
  resources: false
  prompts: false
```

### 4. Disable the whole server

```yaml
enabled: false
```

## After any change

Inside a Hermes session run `/reload-mcp`, or restart the gateway.

## RUDR9 defaults

- Context7 → Architect + Builder (docs only, no resources/prompts).
- GitHub → default / VCM / Reviewer (whitelist).
- project_fs → Builder only (scoped project path).
