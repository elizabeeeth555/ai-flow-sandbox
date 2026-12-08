# V13 P3: stand-in Messages API that asks for a scripted list of Read/Grep calls and records what comes back.
import json, sys, http.server
PORT, CALLS, OUT = int(sys.argv[1]), json.load(open(sys.argv[2])), sys.argv[3]
SECRET = "dummy-oauth-v13p3"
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
        raw = self.rfile.read(int(self.headers.get("content-length", 0))).decode("utf-8", "replace")
        if "/v1/messages" not in self.path or "count_tokens" in self.path:
            self.send_response(404); self.end_headers(); return
        body = json.loads(raw)
        results = [b for m in body["messages"] if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"]
        tools = [t["name"] for t in body.get("tools", [])]
        with open(OUT, "a") as f:
            f.write(json.dumps({"n": len(results), "tools": tools, "leak_in_body": SECRET in raw, "marker_first": "CONTROL-MARKER" in raw,
                                "last": results[-1] if results else None}) + "\n")
        i = len(results)
        if i < len(CALLS) and "Read" in tools:
            c = CALLS[i]
            ev = message({"type":"tool_use","id":f"toolu_{i}","name":c["name"],"input":{}},
                         {"type":"input_json_delta","partial_json":json.dumps(c["input"])}, "tool_use")
        else:
            ev = message({"type":"text","text":""}, {"type":"text_delta","text":"done"}, "end_turn")
        self.send_response(200); self.send_header("content-type", "text/event-stream"); self.end_headers()
        for e in ev:
            self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
