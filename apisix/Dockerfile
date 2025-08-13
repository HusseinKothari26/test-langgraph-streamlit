FROM apache/apisix:3.9.0-debian

# Set the working directory
WORKDIR /usr/local/apisix

# Install dependencies for building plugins
USER root
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    wget \
    unzip \
    libssl-dev \
    luarocks && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Install LuaRocks packages required by the MCP Bridge plugin
RUN luarocks install lua-resty-http && \
    luarocks install lua-resty-jwt && \
    luarocks install lua-cjson

# Clone and install the MCP Bridge plugin
RUN mkdir -p /usr/local/apisix/plugins/mcp-bridge
COPY ./mcp-bridge /usr/local/apisix/plugins/mcp-bridge

# Configure APISIX to load the MCP Bridge plugin
RUN sed -i "/plugins:$/a\  - mcp-bridge" /usr/local/apisix/conf/config.yaml

# Set up volumes
VOLUME ["/usr/local/apisix/logs", "/usr/local/apisix/conf"]

# Expose ports
EXPOSE 9080 9443 9092

# Set the entry point
CMD ["sh", "-c", "/usr/bin/apisix init && /usr/bin/apisix init_etcd && /usr/local/openresty/bin/openresty -p /usr/local/apisix -g 'daemon off;'"]
