# Local stand-in for the Messages API: first turn asks for one Bash call, second turn records the tool result.
import json, sys, http.server
CMD, OUT = sys.argv[2], sys.argv[3]
def sse(h, events):
    h.send_response(200); h.send_header("content-type", "text/event-stream"); h.end_headers()
    for e in events:
        h.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
def message(block, delta, stop):
    return [{"type":"message_start","message":{"id":"msg_1","type":"message","role":"assistant","model":"mock","content":[],"stop_reason":None,"stop_sequence":None,"usage":{"input_tokens":1,"output_tokens":1}}},
            {"type":"content_block_start","index":0,"content_block":block},
            {"type":"content_block_delta","index":0,"delta":delta},
            {"type":"content_block_stop","index":0},
            {"type":"message_delta","delta":{"stop_reason":stop,"stop_sequence":None},"usage":{"output_tokens":1}},
            {"type":"message_stop"}]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_HEAD(self): self.send_response(200); self.end_headers()
    def do_GET(self): self.send_response(404); self.end_headers()
    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("content-length", 0)))
        if "/v1/messages" not in self.path or "count_tokens" in self.path:
            self.send_response(404); self.end_headers(); return
        body = json.loads(raw)
        results = [b for m in body["messages"] if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
        auth = self.headers.get("authorization", "")
        with open(OUT, "a") as f:
            f.write(json.dumps({"auth_is_dummy_bearer": auth == "Bearer dummy-oauth-v6", "has_x_api_key": "x-api-key" in self.headers,
                "tools": [t["name"] for t in body.get("tools", [])], "claude_md_in_request": "V6-CLAUDEMD-MARKER" in raw.decode(),
                "tool_result": results[-1]["content"] if results else None}) + "\n")
        if results or not any(t["name"] == "Bash" for t in body.get("tools", [])):
            sse(self, message({"type":"text","text":""}, {"type":"text_delta","text":"done"}, "end_turn"))
        else:
            sse(self, message({"type":"tool_use","id":"toolu_1","name":"Bash","input":{}}, {"type":"input_json_delta","partial_json":json.dumps({"command":CMD})}, "tool_use"))
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
