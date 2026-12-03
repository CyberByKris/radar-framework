import copy
import importlib.util
import json
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = REPO_ROOT / "scripts" / "build_reference_registry.py"
SPEC = importlib.util.spec_from_file_location("build_reference_registry", MODULE_PATH)
REGISTRY_MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(REGISTRY_MODULE)


class ReferenceRegistryValidationTests(unittest.TestCase):
    def setUp(self):
        registry_path = REPO_ROOT / "research" / "reference-registry.json"
        self.registry = json.loads(registry_path.read_text(encoding="utf-8"))

    def test_authoritative_registry_is_valid(self):
        validated = REGISTRY_MODULE.validate_registry(copy.deepcopy(self.registry))
        self.assertEqual(validated["references"][0]["reference_id"], "RADAR-REF-2026-001")

    def test_duplicate_identifier_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"].append(copy.deepcopy(candidate["references"][0]))
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "duplicate reference identifier"):
            REGISTRY_MODULE.validate_registry(candidate)

    def test_unsupported_relationship_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"][0]["relationships_to_radar"] = ["Endorses RADAR"]
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "unsupported values"):
            REGISTRY_MODULE.validate_registry(candidate)

    def test_incorrect_assessment_url_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"][0]["social_media"]["canonical_assessment_url"] = "https://example.com/"
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "canonical assessment URL"):
            REGISTRY_MODULE.validate_registry(candidate)

    def test_invalid_publication_status_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"][0]["review_status"] = "Published"
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "unsupported value"):
            REGISTRY_MODULE.validate_registry(candidate)

    def test_linkedin_published_requires_publication_metadata(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"][0].pop("linkedin_post_url")
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "requires publication date and post URL"):
            REGISTRY_MODULE.validate_registry(candidate)

    def test_linkedin_metadata_requires_published_status(self):
        candidate = copy.deepcopy(self.registry)
        candidate["references"][0]["review_status"] = "LinkedIn ready"
        with self.assertRaisesRegex(REGISTRY_MODULE.RegistryValidationError, "requires LinkedIn published status"):
            REGISTRY_MODULE.validate_registry(candidate)


if __name__ == "__main__":
    unittest.main()
