from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task
    def load_events_page(self):
        self.client.get(
            "/events?user=locust_user",
            name="/events"
        )
