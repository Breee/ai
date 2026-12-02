# Optional MCP experiments (disabled)
Baseline has no MCP servers. Test gopls first, then Context7, Kubernetes, Grafana, GitLab, GitHub and Argo CD individually. For gopls, inspect `gopls mcp -help` and use the following candidate in AgentSync TOML only after validating the installed version:

```toml
[mcp_servers.gopls]
command = "gopls"
args = ["mcp"]
```

Change existing `[mcp]` enabled to true, preview generated configs, and verify only intended servers are loaded. Do not embed tokens. Do not enable production servers without scoped credentials. See https://dallay.github.io/agentsync/guides/mcp/.
