from __future__ import annotations

from config_impact_lint.models import Rule

PROJECT_NAME = 'config-impact-lint'
DESCRIPTION = 'Score risky configuration diffs before deployment.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = 'timeout changed from 30s to 1s cache disabled feature enabled for all'
MEDIUM_SAMPLE = '\\bcache\\s*[:=]?\\s*disabled\\b'
CLEAN_SAMPLE = 'timeout changed from 30s to 35s cache ttl adjusted from 300 to 360'

RULES = (
    Rule(
        code='sharp-timeout-change',
        severity='high',
        pattern='\\btimeout.{0,30}\\b(1s|0s|disabled)\\b',
        message='timeout changed to a risky value',
        recommendation='Run load and rollback checks before deploy.',
    ),
    Rule(
        code='cache-disabled',
        severity='medium',
        pattern='\\bcache\\s*[:=]?\\s*disabled\\b',
        message='cache appears disabled',
        recommendation='Estimate load impact and warmup behavior.',
    ),
    Rule(
        code='global-feature-enable',
        severity='low',
        pattern='\\b(enabled for all|rollout\\s*[:=]\\s*100)\\b',
        message='feature appears globally enabled',
        recommendation='Confirm staged rollout and monitoring.',
    ),
)
