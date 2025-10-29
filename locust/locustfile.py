from locust import HttpUser, task, between
import os

class LinkExtractorUser(HttpUser):
    wait_time = between(1, 3)
    host = os.getenv("TARGET_URL", "http://extractor-python:5000")

    @task
    def extract_links(self):
        urls = [
            "https://example.com",
            "https://wikipedia.org",
            "https://python.org",
            "https://ruby-lang.org",
            "https://docker.com",
            "https://github.com",
            "https://gitlab.com",
            "https://stackoverflow.com",
            "https://medium.com",
            "https://nytimes.com"
        ]
        for url in urls:
            self.client.get(f"/extract?url={url}")
