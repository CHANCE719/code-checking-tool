from __future__ import annotations

from ..models import KyrjMetricResult


def render_json_report(result: KyrjMetricResult) -> str:
    import json

    return json.dumps(result.to_dict(), ensure_ascii=False, indent=2)
