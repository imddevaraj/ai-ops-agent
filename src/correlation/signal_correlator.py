class SignalCorrelator:
    def correlate(self, findings: list, memory):
        """
        Convert raw log findings into structured, domain-specific signals.
        """

        for finding in findings:
            tool = finding["tool"]
            output = finding["output"]

            # We only correlate based on log search results
            if tool != "insightops_log_search":
                continue

            for log in output:
                log_lower = log.lower()

                # --- PASS DOMAIN SIGNALS ---
                if "pass-" in log_lower:
                    if "timeout" in log_lower:
                        memory.add_signal(
                            signal_type="pass-service-dependency-timeout",
                            description="Timeout while processing pass-related request",
                            evidence=log
                        )

                # --- CREDENTIAL DOMAIN SIGNALS ---
                if "credential-" in log_lower:
                    if "optimistic lock" in log_lower:
                        memory.add_signal(
                            signal_type="credential-concurrency-issue",
                            description="Optimistic locking conflict in credential service",
                            evidence=log
                        )

                # --- GENERIC API FAILURE SIGNALS ---
                if "status:500" in log_lower or " 500 " in log_lower:
                    memory.add_signal(
                        signal_type="api-5xx-error",
                        description="HTTP 5xx error detected",
                        evidence=log
                    )

        return memory
