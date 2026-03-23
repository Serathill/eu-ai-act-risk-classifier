"""
Command-line interface for the EU AI Act Risk Classifier.

Usage:
    ai-act-classify --system-type chatbot --sector retail
    ai-act-classify --system-type recruitment --sector employment --affects-people
    ai-act-classify --system-type social_scoring
    ai-act-classify --interactive
    ai-act-classify --list-sectors
    ai-act-classify --list-types
"""

from __future__ import annotations

import json
import sys

import click

from . import __version__
from .classifier import classify
from .models import AISystem, RiskCategory, Sector, SystemType

# ANSI color codes for terminal output
COLORS = {
    RiskCategory.PROHIBITED: "red",
    RiskCategory.HIGH_RISK: "yellow",
    RiskCategory.LIMITED_RISK: "cyan",
    RiskCategory.MINIMAL_RISK: "green",
    RiskCategory.GPAI: "magenta",
}

RISK_ICONS = {
    RiskCategory.PROHIBITED: "X",
    RiskCategory.HIGH_RISK: "!",
    RiskCategory.LIMITED_RISK: "~",
    RiskCategory.MINIMAL_RISK: ".",
    RiskCategory.GPAI: "*",
}


@click.command()
@click.option(
    "--system-type",
    type=click.Choice([t.value for t in SystemType], case_sensitive=False),
    help="Type of AI system to classify.",
)
@click.option(
    "--sector",
    type=click.Choice([s.value for s in Sector], case_sensitive=False),
    default="other",
    help="Sector where the system operates.",
)
@click.option(
    "--affects-people",
    is_flag=True,
    default=False,
    help="System makes or influences decisions about natural persons.",
)
@click.option(
    "--uses-biometric",
    is_flag=True,
    default=False,
    help="System processes biometric data.",
)
@click.option(
    "--real-time-biometric",
    is_flag=True,
    default=False,
    help="Biometric identification happens in real-time.",
)
@click.option(
    "--gpai-provider",
    is_flag=True,
    default=False,
    help="This is a general-purpose AI model provider.",
)
@click.option(
    "--systemic-risk",
    is_flag=True,
    default=False,
    help="GPAI model poses systemic risk (>10^25 FLOPs).",
)
@click.option(
    "--safety-component",
    is_flag=True,
    default=False,
    help="System is a safety component of an Annex I product.",
)
@click.option(
    "--law-enforcement",
    is_flag=True,
    default=False,
    help="System is used by law enforcement.",
)
@click.option(
    "--public-spaces",
    is_flag=True,
    default=False,
    help="System operates in publicly accessible spaces.",
)
@click.option(
    "--name",
    default="",
    help="Human-readable name for the system.",
)
@click.option(
    "--description",
    default="",
    help="Free-text description for additional context.",
)
@click.option(
    "--json-output",
    "json_out",
    is_flag=True,
    default=False,
    help="Output result as JSON.",
)
@click.option(
    "--interactive",
    is_flag=True,
    default=False,
    help="Run in interactive mode with guided questions.",
)
@click.option(
    "--list-sectors",
    is_flag=True,
    default=False,
    help="List all available sectors.",
)
@click.option(
    "--list-types",
    is_flag=True,
    default=False,
    help="List all available system types.",
)
@click.version_option(version=__version__, prog_name="eu-ai-act-classifier")
def main(
    system_type: str | None,
    sector: str,
    affects_people: bool,
    uses_biometric: bool,
    real_time_biometric: bool,
    gpai_provider: bool,
    systemic_risk: bool,
    safety_component: bool,
    law_enforcement: bool,
    public_spaces: bool,
    name: str,
    description: str,
    json_out: bool,
    interactive: bool,
    list_sectors: bool,
    list_types: bool,
) -> None:
    """Classify an AI system by EU AI Act (Regulation 2024/1689) risk category.

    Determines whether your AI system is Prohibited, High-Risk, Limited Risk,
    Minimal Risk, or a GPAI model - and lists the specific obligations that apply.

    Examples:

        ai-act-classify --system-type chatbot --sector retail

        ai-act-classify --system-type recruitment --sector employment --affects-people

        ai-act-classify --system-type social_scoring --json-output

        ai-act-classify --interactive
    """
    if list_sectors:
        _print_sectors()
        return

    if list_types:
        _print_types()
        return

    if interactive:
        system_type, sector, affects_people, uses_biometric, gpai_provider, systemic_risk, name = (
            _interactive_mode()
        )

    if not system_type:
        click.echo("Error: --system-type is required (or use --interactive).", err=True)
        click.echo("Run with --help for usage information.", err=True)
        sys.exit(1)

    system = AISystem(
        system_type=system_type,
        sector=sector,
        name=name,
        affects_people=affects_people,
        uses_biometric=uses_biometric,
        is_real_time_biometric=real_time_biometric,
        is_gpai_provider=gpai_provider,
        gpai_systemic_risk=systemic_risk,
        is_safety_component=safety_component,
        used_by_law_enforcement=law_enforcement,
        used_in_public_spaces=public_spaces,
        description=description,
    )

    result = classify(system)

    if json_out:
        click.echo(json.dumps(result.to_dict(), indent=2))
    else:
        _print_result(result, name)


def _print_result(result, name: str) -> None:
    """Print a formatted classification result to the terminal."""
    category = result.category
    color = COLORS.get(category, "white")
    icon = RISK_ICONS.get(category, "?")

    click.echo("")
    click.secho(f"  [{icon}] {category.value}", fg=color, bold=True)
    if name:
        click.echo(f"  System: {name}")
    click.echo("")
    click.echo(f"  {result.reasoning}")
    click.echo("")

    if result.articles:
        click.secho("  Relevant Articles:", bold=True)
        click.echo(f"  {', '.join(result.articles)}")
        click.echo("")

    if result.annex_ref:
        click.secho("  Annex Reference:", bold=True)
        click.echo(f"  {result.annex_ref}")
        click.echo("")

    if result.obligations:
        click.secho(f"  Obligations ({len(result.obligations)}):", bold=True)
        for i, ob in enumerate(result.obligations, 1):
            click.echo(f"  {i:2d}. {ob}")
        click.echo("")

    if result.deadline:
        click.secho("  Compliance Deadline:", bold=True)
        click.echo(f"  {result.deadline}")
        click.echo("")

    click.echo("  ---")
    click.echo("  Need help with EU AI Act compliance?")
    click.echo("  https://devidevs.com/eu-ai-act-consulting")
    click.echo("")


def _print_sectors() -> None:
    """Print all available sectors."""
    click.secho("Available sectors:", bold=True)
    for s in Sector:
        click.echo(f"  {s.value}")


def _print_types() -> None:
    """Print all available system types."""
    click.secho("Available system types:", bold=True)
    for t in SystemType:
        click.echo(f"  {t.value}")


def _interactive_mode() -> tuple:
    """Run interactive classification with guided questions."""
    click.secho("\n  EU AI Act Risk Classifier - Interactive Mode\n", bold=True)

    name = click.prompt("  System name (optional)", default="", show_default=False)

    click.echo("\n  System types:")
    types = [t.value for t in SystemType]
    for i, t in enumerate(types, 1):
        click.echo(f"    {i:2d}. {t}")
    type_idx = click.prompt("\n  Select system type (number)", type=int) - 1
    system_type = types[max(0, min(type_idx, len(types) - 1))]

    click.echo("\n  Sectors:")
    sectors = [s.value for s in Sector]
    for i, s in enumerate(sectors, 1):
        click.echo(f"    {i:2d}. {s}")
    sector_idx = click.prompt("\n  Select sector (number)", type=int) - 1
    sector = sectors[max(0, min(sector_idx, len(sectors) - 1))]

    affects = click.confirm(
        "\n  Does the system make or influence decisions about people?",
        default=False,
    )
    biometric = click.confirm(
        "  Does the system process biometric data?",
        default=False,
    )
    gpai = click.confirm(
        "  Is this a general-purpose AI model (like GPT, Claude)?",
        default=False,
    )
    systemic = False
    if gpai:
        systemic = click.confirm(
            "  Does the model have systemic risk (>10^25 FLOPs)?",
            default=False,
        )

    return system_type, sector, affects, biometric, gpai, systemic, name


if __name__ == "__main__":
    main()
