"""Responsive/mobile layout and consistent-metric guards for the frontend.

No headless browser is installed in this environment, so these checks verify the
overflow-safe Tailwind layout classes and run runtime assertions on the shared
metric formatters. Visual browser E2E remains in Phase 6.2.
"""

import subprocess
from pathlib import Path

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
DASHBOARD = FRONTEND / "app/dashboard/page.tsx"
WORKSPACE = FRONTEND / "app/subjects/[id]/page.tsx"
UI = FRONTEND / "components/ui.tsx"
LAYOUT = FRONTEND / "app/layout.tsx"
METRICS = FRONTEND / "lib/metrics.ts"


def test_mobile_viewport_meta():
    source = LAYOUT.read_text()
    assert 'width: "device-width"' in source
    assert "initialScale: 1" in source


def test_dashboard_metric_cards_are_overflow_safe():
    source = DASHBOARD.read_text()
    assert 'mx-auto min-w-0 max-w-7xl px-3 py-8 sm:px-6' in source
    assert 'className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4"' in source
    assert 'className="grid gap-4 sm:grid-cols-2"' in source
    assert 'className="flex min-w-0 items-center gap-4 p-5"' in source
    assert 'className="group min-w-0 p-5 transition-shadow hover:shadow-lg"' in source
    assert source.count("break-words") >= 3
    assert "min-w-[" not in source and "w-[" not in source
    assert "whitespace-nowrap" not in source


def test_subject_workspace_metric_cards_are_overflow_safe():
    source = WORKSPACE.read_text()
    assert 'mx-auto min-w-0 max-w-7xl px-3 py-6 sm:px-6' in source
    assert 'grid min-w-0 grid-cols-2 gap-3 sm:grid-cols-4' in source
    assert 'grid min-w-0 gap-4 sm:grid-cols-3' in source
    assert 'grid min-w-0 grid-cols-2 gap-3 sm:grid-cols-4' in source
    assert 'min-w-0 rounded-lg border border-slate-100 p-3' in source
    assert 'className="min-w-0 p-5"' in source
    assert 'min-w-0 p-5 text-center' in source
    assert source.count("break-words") >= 6
    assert "min-w-[" not in source and "w-[" not in source
    # Only the horizontally scrollable tab strip may use nowrap.
    assert source.count("whitespace-nowrap") == 2
    assert 'overflow-x-auto no-scrollbar' in source
    stat = UI.read_text()
    assert '<Card className="min-w-0 p-4">' in stat
    assert "break-words" in stat
    assert "shrink-0" in stat


def test_metric_wiring_avoids_zero_of_zero_and_nan():
    helpers = METRICS.read_text()
    assert "Number.isFinite" in helpers
    assert "toFixed(1)" in helpers
    assert '"No question-based progress yet"' in helpers
    for page in (DASHBOARD, WORKSPACE):
        source = page.read_text()
        assert "normalizeProgress" in source
        assert "formatPercentage" in source
        assert "formatUniqueProgress" in source
        assert "0 of 0" not in source and "0 / 0" not in source
        assert '"NaN"' not in source
    workspace = WORKSPACE.read_text()
    assert "uniqueConceptCount(analysis)" in workspace
    assert '"backlog", "regular"' in workspace
    assert '/api/me/dashboard?scope=${scope}' in workspace
    assert "analysis?.distinct_concepts" not in workspace


def test_frontend_metric_helper_runtime_checks():
    result = subprocess.run(
        ["node", "scripts/check-metrics.mjs"],
        cwd=FRONTEND,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "assertions passed" in result.stdout
