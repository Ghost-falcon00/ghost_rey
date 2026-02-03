import json
from typing import List
from app.models.inbound import Inbound

class XrayConfigBuilder:
    def __init__(self):
        self.template = {
            "log": {"loglevel": "warning"},
            "inbounds": [],
            "outbounds": [
                {"protocol": "freedom", "tag": "direct"},
                {"protocol": "blackhole", "tag": "block"}
            ],
            "routing": {
                "rules": [
                    {"type": "field", "outboundTag": "block", "ip": ["geoip:private"]}
                ]
            }
        }

    def build(self, inbounds: List[Inbound]) -> str:
        for inbound in inbounds:
            if not inbound.enable:
                continue
                
            inbound_config = {
                "port": inbound.port,
                "protocol": inbound.protocol,
                "settings": inbound.settings,
                "streamSettings": inbound.stream_settings,
                "tag": f"inbound-{inbound.id}"
            }
            self.template["inbounds"].append(inbound_config)
            
        return json.dumps(self.template, indent=2)
