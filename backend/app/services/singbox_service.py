import json
from typing import List
from app.models.inbound import Inbound

class SingBoxConfigBuilder:
    def __init__(self):
        self.template = {
            "log": {"level": "warn"},
            "inbounds": [],
            "outbounds": [
                {"type": "direct", "tag": "direct"},
                {"type": "block", "tag": "block"}
            ],
            "route": {
                "rules": [
                    {"protocol": "bittorrent", "outbound": "block"}
                ]
            }
        }

    def build(self, inbounds: List[Inbound]) -> str:
        for inbound in inbounds:
            if not inbound.enable:
                continue
            
            sb_inbound = {
                "tag": f"inbound-{inbound.id}",
                "listen": "::",
                "listen_port": inbound.port,
            }

            settings = inbound.settings or {}
            
            if inbound.protocol == "hysteria2":
                sb_inbound["type"] = "hysteria2"
                sb_inbound["users"] = settings.get("users", [])
                sb_inbound["masquerade"] = settings.get("masquerade", "https://bing.com")
                if settings.get("obfs"):
                    sb_inbound["obfs"] = {
                        "type": "salamander",
                        "password": settings["obfs"]
                    }
                # TLS logic would go here (cert paths)
                sb_inbound["tls"] = self._get_tls_config(settings)

            elif inbound.protocol == "vless":
                sb_inbound["type"] = "vless"
                sb_inbound["users"] = settings.get("users", [])
                
                # Check for Reality
                if settings.get("security") == "reality":
                    sb_inbound["tls"] = {
                        "enabled": True,
                        "server_name": settings.get("sni"),
                        "reality": {
                            "enabled": True,
                            "handshake": {"server": settings.get("sni"), "server_port": 443},
                            "private_key": settings.get("private_key"),
                            "short_id": settings.get("short_ids", [])
                        }
                    }
                else:
                    sb_inbound["tls"] = self._get_tls_config(settings)

            elif inbound.protocol == "tuic":
                sb_inbound["type"] = "tuic"
                sb_inbound["users"] = settings.get("users", [])
                sb_inbound["congestion_control"] = "bbr"
                sb_inbound["tls"] = self._get_tls_config(settings)

            else:
                # Fallback for generic/other configs
                sb_inbound["type"] = inbound.protocol
                sb_inbound.update(settings)

            self.template["inbounds"].append(sb_inbound)
            
        return json.dumps(self.template, indent=2)

    def _get_tls_config(self, settings: dict) -> dict:
        """Helper to generate standard TLS config"""
        if not settings.get("tls_enabled", True):
            return {"enabled": False}
            
        return {
            "enabled": True,
            "server_name": settings.get("sni", "example.com"),
            "certificate_path": settings.get("cert_path", "/core/cert.pem"),
            "key_path": settings.get("key_path", "/core/key.pem"),
            "alpn": settings.get("alpn", ["h2", "http/1.1"])
        }
