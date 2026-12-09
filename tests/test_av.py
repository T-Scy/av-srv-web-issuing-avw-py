###############################################################################
# Copyright (c) 2026 European Commission
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
###############################################################################
"""Age Verification (AV) customizations of the upstream frontend."""

import json
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "app" / "static"
BACKEND = "https://backend.test"


def _post(client, path, payload):
    return client.post(path, data={"payload": json.dumps(payload)})


def _html(response):
    return response.get_data(as_text=True)


class TestLandingPage:
    def test_av_landing_page(self, client):
        response = client.get("/")
        html = _html(response)
        assert response.status_code == 200
        assert "<title>EU AV Test Issuer</title>" in html
        assert "EU Age Verification Issuer" in html
        assert 'href="https://fe.test/credential_offer"' in html
        assert "https://github.com/eu-digital-identity-wallet/av-srv-web-issuing-avw-py" in html
        assert "For testing purposes only" in html

    def test_landing_page_has_no_revocation(self, client):
        html = _html(client.get("/"))
        assert "revocation" not in html.lower()


class TestLogos:
    def test_metadata_logo_png_is_the_av_logo(self, client):
        # The backend publishes <frontend_url>/ic-logo.png as the issuer logo.
        response = client.get("/ic-logo.png")
        assert response.status_code == 200
        assert response.data == (STATIC / "images" / "ic-logo.png").read_bytes()
        response.close()

    def test_logo_svg_is_the_av_logo(self, client):
        response = client.get("/ic-logo.svg")
        assert response.status_code == 200
        assert response.data == (STATIC / "images" / "ic-logo.svg").read_bytes()
        assert response.data != (STATIC / "ic-logo.svg").read_bytes()
        response.close()


class TestForm:
    PAYLOAD = {
        "mandatory_attributes": {"age_over_18": {"type": "bool"}},
        "optional_attributes": {"age_over_21": {"type": "bool"}},
        "redirect_url": f"{BACKEND}/dynamic/form",
    }

    def test_av_form_text(self, client):
        response = _post(client, "/display_form", self.PAYLOAD)
        html = _html(response)
        assert response.status_code == 200
        assert "<title>Form for your Age Verification</title>" in html
        assert "Age Verification Credential" in html
        assert "EUDI Wallet Credential" not in html

    def test_age_over_cascade_script_is_nonced(self, client):
        html = _html(_post(client, "/display_form", self.PAYLOAD))
        nonce = html.split('<script nonce="', 1)[1].split('"', 1)[0]
        script = html.split(f'<script nonce="{nonce}">', 1)[1].split("</script>", 1)[0]
        assert "Age Over Cascade Logic" in script
        assert "age_over_" in script


class TestCredentialOffer:
    def test_empty_format_groups_are_not_shown(self, client):
        # The test backend publishes one mdoc credential and no SD-JWT VC.
        html = _html(_post(client, "/display_credential_offer", {"redirect_url": f"{BACKEND}/"}))
        assert "mdoc format" in html
        assert "sd-jwt vc format" not in html
