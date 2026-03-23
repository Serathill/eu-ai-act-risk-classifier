"""Tests for the CLI interface."""

from click.testing import CliRunner

from ai_act_classifier.cli import main

runner = CliRunner()


class TestCLI:
    """Test the Click CLI commands."""

    def test_chatbot_classification(self):
        result = runner.invoke(main, ["--system-type", "chatbot", "--sector", "retail"])
        assert result.exit_code == 0
        assert "LIMITED_RISK" in result.output

    def test_social_scoring_prohibited(self):
        result = runner.invoke(main, ["--system-type", "social_scoring"])
        assert result.exit_code == 0
        assert "PROHIBITED" in result.output

    def test_recruitment_high_risk(self):
        result = runner.invoke(
            main,
            [
                "--system-type",
                "recruitment",
                "--sector",
                "employment",
                "--affects-people",
            ],
        )
        assert result.exit_code == 0
        assert "HIGH_RISK" in result.output

    def test_gpai_provider(self):
        result = runner.invoke(
            main,
            [
                "--system-type",
                "general_purpose",
                "--gpai-provider",
            ],
        )
        assert result.exit_code == 0
        assert "GPAI" in result.output

    def test_json_output(self):
        result = runner.invoke(
            main,
            [
                "--system-type",
                "chatbot",
                "--sector",
                "retail",
                "--json-output",
            ],
        )
        assert result.exit_code == 0
        assert '"category": "LIMITED_RISK"' in result.output

    def test_version(self):
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "1.0.0" in result.output

    def test_no_args_fails(self):
        result = runner.invoke(main, [])
        assert result.exit_code != 0

    def test_list_sectors(self):
        result = runner.invoke(main, ["--list-sectors"])
        assert result.exit_code == 0
        assert "financial" in result.output
        assert "employment" in result.output

    def test_list_types(self):
        result = runner.invoke(main, ["--list-types"])
        assert result.exit_code == 0
        assert "chatbot" in result.output
        assert "recruitment" in result.output

    def test_with_name(self):
        result = runner.invoke(
            main,
            [
                "--system-type",
                "chatbot",
                "--name",
                "Customer Support Bot",
            ],
        )
        assert result.exit_code == 0
        assert "Customer Support Bot" in result.output

    def test_help(self):
        result = runner.invoke(main, ["--help"])
        assert result.exit_code == 0
        assert "Classify an AI system" in result.output

    def test_consulting_link_in_output(self):
        result = runner.invoke(main, ["--system-type", "chatbot"])
        assert result.exit_code == 0
        assert "devidevs.com" in result.output
