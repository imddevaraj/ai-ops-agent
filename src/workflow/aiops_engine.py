from evaluation.rca_evaluator import RCAEvaluator

class AIOpsEngine:
    def __init__(self, planner, executor, tool_registry, llm_client, rca_schema):
        self.planner = planner
        self.executor = executor
        self.tool_registry = tool_registry
        self.correlator = SignalCorrelator()
        self.rca_generator = RCAGenerator(llm_client)
        self.rca_guard = RCAGuard(rca_schema)
        self.rca_evaluator = RCAEvaluator(llm_client)

    def investigate(self, incident: dict):
        tool_view = self.tool_registry.get_tool_view()
        plan = self.planner.plan(incident, tool_view)

        findings = self.executor.execute(plan)

        memory = IncidentMemory(incident["id"])
        for f in findings:
            memory.add_finding(f)

        memory = self.correlator.correlate(findings, memory)
        signals = memory.get_signals()

        rca = self.rca_generator.generate(incident, signals)
        valid, message = self.rca_guard.validate(rca, signals)

        if not valid:
            return {
                "incident_id": incident["id"],
                "status": "RCA_REJECTED",
                "reason": message
            }

        evaluation = self.rca_evaluator.evaluate(
            incident=incident,
            signals=signals,
            rca=rca
        )

        return {
            "incident_id": incident["id"],
            "status": "RCA_GENERATED",
            "signals": signals,
            "rca": rca,
            "evaluation": evaluation
        }
