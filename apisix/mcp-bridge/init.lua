local core = require("apisix.core")
local plugin = require("apisix.plugin")
local http = require("resty.http")
local json = require("cjson.safe")

local plugin_name = "mcp-bridge"

local schema = {
    type = "object",
    properties = {
        upstream_url = {type = "string"},
        timeout = {type = "integer", minimum = 1, default = 60},
        headers_to_forward = {
            type = "array",
            items = {type = "string"},
            default = {"authorization", "content-type"}
        }
    },
    required = {"upstream_url"}
}

local _M = {
    version = 0.1,
    priority = 750,
    name = plugin_name,
    schema = schema
}

function _M.check_schema(conf)
    return core.schema.check(schema, conf)
end

function _M.access(conf, ctx)
    local httpc = http.new()
    local uri = core.request.get_uri(ctx)
    local method = ngx.req.get_method()
    
    -- Set timeout
    httpc:set_timeout(conf.timeout * 1000)
    
    -- Read request body
    ngx.req.read_body()
    local body = ngx.req.get_body_data()
    
    -- Forward headers
    local headers = {}
    for _, header_name in ipairs(conf.headers_to_forward) do
        local header_value = core.request.header(ctx, header_name)
        if header_value then
            headers[header_name] = header_value
        end
    end
    
    -- Add MCP-specific headers if needed
    headers["x-mcp-bridge"] = "apisix"
    
    -- Build the upstream URL
    local upstream_url = conf.upstream_url
    if not string.match(upstream_url, "/$") and not string.match(uri, "^/") then
        upstream_url = upstream_url .. "/"
    end
    
    local target_url = upstream_url .. string.sub(uri, string.len("/mcp") + 1)
    
    -- Make the request to upstream MCP server
    local res, err = httpc:request_uri(target_url, {
        method = method,
        body = body,
        headers = headers,
        ssl_verify = false
    })
    
    if not res then
        core.log.error("failed to request: ", err)
        return 500, {message = "Failed to connect to upstream MCP server"}
    end
    
    -- Forward response headers
    for k, v in pairs(res.headers) do
        core.response.set_header(k, v)
    end
    
    -- Return the response
    return res.status, res.body
end

return _M
