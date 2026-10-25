# Learning diagrams

These diagrams are included both as editable Mermaid source and as rendered PNG previews. GitHub can also render the Mermaid source in compatible Markdown views.

## AI-assisted software delivery loop

The first diagram shows how requirements, small changes, testing, adversarial review, and human approval fit together. It intentionally loops back after changes and only allows release after approval.

- [Mermaid source](software-delivery-loop.mmd)
- [Rendered PNG](software-delivery-loop.png)

## Local MCP capstone boundary

The second diagram shows a local MCP host/client/server flow and makes the stdio logging boundary visible. The classroom tool has no external service, credentials, persistent data, or deployment.

- [Mermaid source](mcp-local-architecture.mmd)
- [Rendered PNG](mcp-local-architecture.png)

Regenerate the PNG previews from this directory with `manus-render-diagram <source.mmd> <output.png>` where that utility is available, or use another Mermaid-compatible renderer. The `.mmd` sources remain the canonical diagrams.
