class IncidentMemory:
    def __init__(self, incident_id: str):
        self.incident_id = incident_id
        self.signals = []
        self.raw_findings = []

    def add_finding(self, finding: dict):
        self.raw_findings.append(finding)

    def add_signal(self, signal_type: str, description: str, evidence):
        self.signals.append({
            "type": signal_type,
            "description": description,
            "evidence": evidence
        })

    def get_signals(self):
        return self.signals

    def snapshot(self):
        return {
            "incident_id": self.incident_id,
            "signals": self.signals,
            "raw_findings": self.raw_findings
        }
