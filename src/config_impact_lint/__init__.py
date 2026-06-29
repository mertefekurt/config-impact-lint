"""Package entry points for config-impact-lint."""

from config_impact_lint.core import audit_records, read_records
from config_impact_lint.models import AuditReport, Finding, Rule

__all__ = ["AuditReport", "Finding", "Rule", "audit_records", "read_records"]
__version__ = "0.1.0"
