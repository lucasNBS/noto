from django.test import SimpleTestCase
from django.urls import reverse


class DocumentationTests(SimpleTestCase):
    def test_swagger_ui_loads_the_schema(self):
        response = self.client.get(reverse("swagger-ui"))
        self.assertContains(response, reverse("schema"))

    def test_api_contract(self):
        response = self.client.get(reverse("schema"), HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        paths = response.json()["paths"]
        self.assertEqual(
            {path.split("/")[1] for path in paths},
            {"accounts", "folders", "notes", "permissions", "tags"},
        )
        for operations in paths.values():
            for operation in operations.values():
                self.assertTrue(operation["summary"])

        self.assertEqual(paths["/accounts/api/user/"]["get"]["security"], [{"refresh_token": []}])
        starred = paths["/notes/api/starred/"]["get"]
        self.assertEqual(
            {param["name"] for param in starred["parameters"]},
            {"limit", "offset", "title", "tags", "start-date", "end-date"},
        )
        self.assertNotIn("requestBody", paths["/notes/api/{id}/favorite/"]["post"])
