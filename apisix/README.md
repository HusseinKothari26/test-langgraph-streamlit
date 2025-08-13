# Apache APISIX with MCP Bridge Plugin

This directory contains the Dockerfile and related files for building and deploying Apache APISIX with the MCP Bridge plugin.

## Building the Docker Image

```bash
docker build -t apisix-mcp-bridge .
```

## Running the Container

```bash
docker run -d --name apisix-gateway \
  -v $(pwd)/conf:/usr/local/apisix/conf \
  -v $(pwd)/logs:/usr/local/apisix/logs \
  -p 9080:9080 -p 9443:9443 \
  apisix-mcp-bridge
```

## MCP Bridge Plugin

The Model Context Protocol (MCP) Bridge plugin allows APISIX to act as an intermediary between clients and MCP-compatible LLM services. 

### Configuration

To configure the MCP Bridge plugin, add it to your route configuration:

```json
{
  "uri": "/mcp/*",
  "plugins": {
    "mcp-bridge": {
      "upstream_url": "http://your-mcp-server:8080",
      "timeout": 60
    }
  },
  "upstream": {
    "type": "roundrobin",
    "nodes": {
      "your-mcp-server:8080": 1
    }
  }
}
```

## Note

You'll need to create the `mcp-bridge` plugin directory and files before building the Docker image.
