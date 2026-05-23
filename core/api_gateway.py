#!/usr/bin/env python3
import os
import json
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

class AgateRPCRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Suppress standard console spam to keep the Termux screen clean
        return

    def do_POST(self):
        if self.path != '/rpc':
            self.send_response(404)
            self.end_headers()
            return

        content_length = int(self.headers['Content-Length'])
        raw_body = self.rfile.read(content_length)
        
        try:
            rpc_request = json.loads(raw_body.decode('utf-8'))
            method = rpc_request.get("method")
            params = rpc_request.get("params", {})
            rpc_id = rpc_request.get("id", 1)
            
            # Route internal validation methods
            if method == "get_network_status":
                response_payload = self.handle_get_status()
            elif method == "submit_compliance_audit":
                response_payload = self.handle_compliance_submit(params)
            else:
                response_payload = {"error": f"Method '{method}' not implemented by core node infrastructure."}
                
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            json_out = {"jsonrpc": "2.0", "result": response_payload, "id": rpc_id}
            self.wfile.write(json.dumps(json_out).encode('utf-8'))
            
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(json.dumps({"error": f"Internal gateway error: {str(e)}"}).encode('utf-8'))

    def handle_get_status(self):
        vault_path = os.path.expanduser("~/.agate_node/vault")
        ledger_file = os.path.join(vault_path, "consensus_memory.json")
        
        if os.path.exists(ledger_file):
            try:
                with open(ledger_file, 'r') as f:
                    data = json.load(f)
                    # Return the latest telemetry matrices from disk
                    return data[-1] if isinstance(data, list) else data
            except Exception:
                pass
        return {"status": "LOCAL_LOOPBACK_ACTIVE", "msg": "Ledger transient or currently locked."}

    def handle_compliance_submit(self, params):
        # Entry hook for automated Blind Adjudication rulesets
        return {"status": "RECEIVED", "compliance_token": "CSaaS_VALIDATED_LOOPBACK"}

def run_gateway():
    # Strict localhost binding to block any external internet sniffing
    server_address = ('127.0.0.1', 28400)
    httpd = HTTPServer(server_address, AgateRPCRequestHandler)
    print("[SUCCESS] Agates Local Network RPC Gateway Listening on http://127.0.0.1:28400/rpc")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Gateway interface tearing down cleanly.")
        httpd.server_close()

if __name__ == '__main__':
    run_gateway()
