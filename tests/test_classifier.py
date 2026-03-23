"""Tests for the EU AI Act Risk Classifier.

30+ test cases covering all risk categories:
- Prohibited practices (Art. 5)
- High-risk systems (Art. 6 + Annex III)
- Limited risk (Art. 50)
- GPAI obligations (Art. 51-56)
- Minimal risk
- Edge cases and batch classification
"""

from ai_act_classifier import AISystem, RiskCategory, classify, classify_batch
from ai_act_classifier.annex_iii import find_matching_areas, get_all_areas, get_annex_reference
from ai_act_classifier.article_5 import get_all_prohibited_practices
from ai_act_classifier.article_50 import get_all_obligations
from ai_act_classifier.gpai import get_gpai_obligations

# ===========================================================================
# PROHIBITED PRACTICES (Art. 5)
# ===========================================================================


class TestProhibitedPractices:
    """Test Article 5 prohibited AI practices."""

    def test_social_scoring_is_prohibited(self):
        system = AISystem(system_type="social_scoring", sector="other")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5" in result.articles
        assert "Art. 5(1)(c)" in result.articles

    def test_manipulation_via_type(self):
        system = AISystem(system_type="manipulation", sector="other")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(a)" in result.articles

    def test_manipulation_via_subliminal_flag(self):
        system = AISystem(system_type="custom", sector="marketing", is_subliminal=True)
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED

    def test_vulnerability_exploitation_via_type(self):
        system = AISystem(system_type="vulnerability_exploitation", sector="other")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(b)" in result.articles

    def test_vulnerability_exploitation_via_flag(self):
        system = AISystem(
            system_type="recommendation",
            sector="retail",
            targets_vulnerable_groups=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED

    def test_predictive_policing(self):
        system = AISystem(system_type="predictive_policing", sector="law_enforcement")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(d)" in result.articles

    def test_real_time_biometric_law_enforcement(self):
        system = AISystem(
            system_type="biometric_identification",
            sector="law_enforcement",
            uses_biometric=True,
            is_real_time_biometric=True,
            used_in_public_spaces=True,
            used_by_law_enforcement=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(h)" in result.articles

    def test_emotion_recognition_workplace_prohibited(self):
        system = AISystem(system_type="emotion_recognition", sector="employment")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(f)" in result.articles

    def test_emotion_recognition_education_prohibited(self):
        system = AISystem(system_type="emotion_recognition", sector="education")
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED

    def test_biometric_categorisation_sensitive(self):
        system = AISystem(
            system_type="biometric_categorisation",
            sector="other",
            uses_biometric=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED
        assert "Art. 5(1)(g)" in result.articles

    def test_prohibited_penalty_in_obligations(self):
        system = AISystem(system_type="social_scoring")
        result = classify(system)
        assert any("35 million" in ob for ob in result.obligations)
        assert any("7%" in ob for ob in result.obligations)

    def test_prohibited_deadline(self):
        system = AISystem(system_type="social_scoring")
        result = classify(system)
        assert "February 2, 2025" in result.deadline


# ===========================================================================
# HIGH-RISK SYSTEMS (Art. 6 + Annex III)
# ===========================================================================


class TestHighRisk:
    """Test Annex III high-risk classification."""

    def test_recruitment_system(self):
        system = AISystem(
            system_type="recruitment",
            sector="employment",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "Annex III" in result.annex_ref
        assert "point 4" in result.annex_ref

    def test_credit_scoring(self):
        system = AISystem(
            system_type="credit_scoring",
            sector="financial",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "point 5" in result.annex_ref

    def test_biometric_identification_non_realtime(self):
        """Non-real-time remote biometric ID is high-risk, not prohibited."""
        system = AISystem(
            system_type="biometric_identification",
            sector="biometric",
            uses_biometric=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "point 1" in result.annex_ref

    def test_law_enforcement_risk_assessment(self):
        system = AISystem(
            system_type="risk_assessment",
            sector="law_enforcement",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "point 6" in result.annex_ref

    def test_migration_asylum(self):
        system = AISystem(
            system_type="automated_decisions",
            sector="migration",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "point 7" in result.annex_ref

    def test_education_assessment(self):
        system = AISystem(
            system_type="automated_decisions",
            sector="education",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK

    def test_justice_system(self):
        system = AISystem(
            system_type="automated_decisions",
            sector="justice",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "point 8" in result.annex_ref

    def test_critical_infrastructure_safety(self):
        system = AISystem(
            system_type="safety_component",
            sector="energy",
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK

    def test_insurance_risk_assessment(self):
        system = AISystem(
            system_type="risk_assessment",
            sector="insurance",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK

    def test_high_risk_has_conformity_assessment(self):
        system = AISystem(system_type="recruitment", sector="employment", affects_people=True)
        result = classify(system)
        assert result.requires_conformity_assessment
        assert any("Conformity assessment" in ob for ob in result.obligations)

    def test_high_risk_deadline(self):
        system = AISystem(system_type="recruitment", sector="employment", affects_people=True)
        result = classify(system)
        assert "August 2, 2026" in result.deadline

    def test_safety_component_annex_i(self):
        """Safety component not matching any Annex III sector falls under Art. 6(1)."""
        system = AISystem(
            system_type="safety_component",
            sector="manufacturing",
            is_safety_component=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.HIGH_RISK
        assert "Art. 6(1)" in result.articles

    def test_high_risk_deployer_obligations(self):
        system = AISystem(
            system_type="credit_scoring",
            sector="financial",
            affects_people=True,
        )
        result = classify(system)
        # Should include deployer obligations when affects_people
        assert any(
            "workers' representatives" in ob.lower() or "human oversight" in ob.lower()
            for ob in result.obligations
        )


# ===========================================================================
# LIMITED RISK (Art. 50)
# ===========================================================================


class TestLimitedRisk:
    """Test Article 50 limited-risk / transparency classification."""

    def test_chatbot_retail(self):
        system = AISystem(system_type="chatbot", sector="retail")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK
        assert "Art. 50" in result.articles

    def test_content_generation(self):
        system = AISystem(system_type="content_generation", sector="marketing")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK
        assert "Art. 50(2)" in result.articles

    def test_deepfake_system(self):
        system = AISystem(system_type="deepfake", sector="entertainment")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK
        assert "Art. 50(4)" in result.articles

    def test_emotion_recognition_non_prohibited_sector(self):
        """Emotion recognition outside workplace/education is limited risk, not prohibited."""
        system = AISystem(system_type="emotion_recognition", sector="healthcare")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK

    def test_limited_risk_deadline(self):
        system = AISystem(system_type="chatbot", sector="other")
        result = classify(system)
        assert "August 2, 2025" in result.deadline


# ===========================================================================
# GPAI (Art. 51-56)
# ===========================================================================


class TestGPAI:
    """Test GPAI model provider classification."""

    def test_gpai_provider(self):
        system = AISystem(
            system_type="general_purpose",
            is_gpai_provider=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.GPAI
        assert "Art. 53" in result.articles

    def test_gpai_systemic_risk(self):
        system = AISystem(
            system_type="general_purpose",
            is_gpai_provider=True,
            gpai_systemic_risk=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.GPAI
        assert "Art. 55" in result.articles
        assert any("adversarial testing" in ob.lower() for ob in result.obligations)

    def test_gpai_has_copyright_obligation(self):
        system = AISystem(system_type="general_purpose", is_gpai_provider=True)
        result = classify(system)
        assert any("copyright" in ob.lower() for ob in result.obligations)

    def test_gpai_deadline(self):
        system = AISystem(system_type="general_purpose", is_gpai_provider=True)
        result = classify(system)
        assert "August 2, 2025" in result.deadline


# ===========================================================================
# MINIMAL RISK
# ===========================================================================


class TestMinimalRisk:
    """Test minimal-risk classification (default)."""

    def test_recommendation_retail(self):
        system = AISystem(system_type="recommendation", sector="retail")
        result = classify(system)
        assert result.category == RiskCategory.MINIMAL_RISK

    def test_monitoring_agriculture(self):
        system = AISystem(system_type="monitoring", sector="agriculture")
        result = classify(system)
        assert result.category == RiskCategory.MINIMAL_RISK

    def test_custom_system_other_sector(self):
        system = AISystem(system_type="custom", sector="other")
        result = classify(system)
        assert result.category == RiskCategory.MINIMAL_RISK

    def test_minimal_has_no_mandatory_obligations(self):
        system = AISystem(system_type="recommendation", sector="retail")
        result = classify(system)
        assert any("No mandatory" in ob for ob in result.obligations)

    def test_minimal_mentions_voluntary_codes(self):
        system = AISystem(system_type="recommendation", sector="retail")
        result = classify(system)
        assert any("Art. 95" in ob for ob in result.obligations)


# ===========================================================================
# CLASSIFICATION PRIORITY AND EDGE CASES
# ===========================================================================


class TestPriorityAndEdgeCases:
    """Test classification priority ordering and edge cases."""

    def test_prohibited_takes_priority_over_high_risk(self):
        """Social scoring in law_enforcement should be prohibited, not high-risk."""
        system = AISystem(
            system_type="social_scoring",
            sector="law_enforcement",
            affects_people=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.PROHIBITED

    def test_gpai_takes_priority_over_limited(self):
        """A GPAI chatbot should be classified as GPAI, not limited risk."""
        system = AISystem(
            system_type="chatbot",
            sector="other",
            is_gpai_provider=True,
        )
        result = classify(system)
        assert result.category == RiskCategory.GPAI

    def test_batch_classify(self):
        systems = [
            AISystem(system_type="chatbot", sector="retail"),
            AISystem(system_type="social_scoring"),
            AISystem(system_type="recruitment", sector="employment", affects_people=True),
        ]
        results = classify_batch(systems)
        assert len(results) == 3
        assert results[0].category == RiskCategory.LIMITED_RISK
        assert results[1].category == RiskCategory.PROHIBITED
        assert results[2].category == RiskCategory.HIGH_RISK

    def test_result_to_dict(self):
        system = AISystem(system_type="chatbot", sector="retail")
        result = classify(system)
        d = result.to_dict()
        assert d["category"] == "LIMITED_RISK"
        assert isinstance(d["articles"], list)
        assert isinstance(d["obligations"], list)

    def test_result_summary(self):
        system = AISystem(system_type="chatbot", sector="retail")
        result = classify(system)
        summary = result.summary()
        assert "LIMITED_RISK" in summary
        assert "Art. 50" in summary

    def test_result_properties(self):
        prohibited = classify(AISystem(system_type="social_scoring"))
        assert prohibited.is_prohibited
        assert not prohibited.is_high_risk

        high = classify(
            AISystem(
                system_type="recruitment",
                sector="employment",
                affects_people=True,
            )
        )
        assert high.is_high_risk
        assert high.requires_conformity_assessment
        assert high.requires_registration

    def test_case_insensitive_input(self):
        system = AISystem(system_type="CHATBOT", sector="RETAIL")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK

    def test_whitespace_trimming(self):
        system = AISystem(system_type="  chatbot  ", sector="  retail  ")
        result = classify(system)
        assert result.category == RiskCategory.LIMITED_RISK


# ===========================================================================
# MODULE REFERENCE FUNCTIONS
# ===========================================================================


class TestReferenceFunctions:
    """Test reference data access functions."""

    def test_get_all_prohibited_practices(self):
        practices = get_all_prohibited_practices()
        assert len(practices) >= 7
        assert all("article" in p for p in practices)

    def test_get_all_annex_areas(self):
        areas = get_all_areas()
        assert len(areas) >= 15
        assert all("reference" in a for a in areas)

    def test_get_annex_reference_format(self):
        areas = find_matching_areas(
            AISystem(system_type="recruitment", sector="employment", affects_people=True)
        )
        assert len(areas) > 0
        ref = get_annex_reference(areas[0])
        assert ref.startswith("Annex III, point")

    def test_get_all_transparency_obligations(self):
        obligations = get_all_obligations()
        assert len(obligations) >= 4

    def test_get_gpai_obligations_base(self):
        obs = get_gpai_obligations(systemic_risk=False)
        assert len(obs) >= 4

    def test_get_gpai_obligations_systemic(self):
        obs = get_gpai_obligations(systemic_risk=True)
        assert len(obs) >= 8
