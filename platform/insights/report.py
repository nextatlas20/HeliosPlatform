"""Insights report builder."""


def build_weekly_report(week: str) -> dict:
    return {"week": week, "sections": ["activation", "retention", "revenue"]}
