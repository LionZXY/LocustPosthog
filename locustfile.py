"""Locust load test against PostHog's /batch/ ingestion endpoint."""
from __future__ import annotations

import os
import random
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List
from uuid import uuid4, UUID
import json


from dotenv import load_dotenv
from locust import FastHttpUser, between, task

load_dotenv()


def _get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Environment variable {name} must be set.")
    return value


POSTHOG_HOST = _get_required_env("POSTHOG_HOST").rstrip("/")
POSTHOG_BATCH_ENDPOINT = os.getenv("POSTHOG_BATCH_ENDPOINT", "/batch/")
if not POSTHOG_BATCH_ENDPOINT.startswith("/"):
    POSTHOG_BATCH_ENDPOINT = "/" + POSTHOG_BATCH_ENDPOINT
POSTHOG_PROJECT_API_KEY = _get_required_env("POSTHOG_PROJECT_API_KEY")

POSTHOG_EVENT_PREFIX = os.getenv("POSTHOG_EVENT_PREFIX", "load_test")
POSTHOG_ENVIRONMENT = os.getenv("POSTHOG_ENVIRONMENT", "load")

POSTHOG_BATCH_SIZE = int(os.getenv("POSTHOG_BATCH_SIZE", "5"))
POSTHOG_WAIT_MIN_S = float(os.getenv("POSTHOG_WAIT_MIN_S", "0.25"))
POSTHOG_WAIT_MAX_S = float(os.getenv("POSTHOG_WAIT_MAX_S", "1.0"))


def build_events(distinct_id: str):
    """Create a PostHog event payload."""
    timestamp = datetime.now(tz=timezone.utc)
    session_id = uuid4()
    
    return [{
			"distinct_id": distinct_id,
			"event": "app_launched",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"timestamp": datetime.now(tz=timezone.utc),
				"version": "3.0.1"
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "$screen",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"$screen_name": "MainActivity"
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "Application Opened",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"from_background": False,
				"version": "3.0.1",
				"build": 1
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "app_launched",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"timestamp": timestamp.second + random.uniform(-100000000, 0),
				"version": "3.0.1"
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_started",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"timer_config_snapshot": {
					"blockingCategories": [
						"Social Media",
						"Entertainment"
					],
					"isBlockingEnabled": True,
					"isIntervalsEnabled": True,
					"restTimeMillis": 300000,
					"totalTimeMillis": 3600000,
					"workTimerMillis": 1500000
				},
				"start_time_utc": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_completed",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"timer_config_snapshot": {
					"blockingCategories": [],
					"isBlockingEnabled": False,
					"isIntervalsEnabled": False,
					"restTimeMillis": 0,
					"totalTimeMillis": 1800000,
					"workTimerMillis": 1800000
				},
				"competition_time": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_paused",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"current_progress": 600000,
				"pause_time": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_resumed",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"current_progress": 120000,
				"resume_time": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_skipped",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"progress_at_skip": 300000,
				"skip_time": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "timer_aborted",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"progress_at_abort": 450000,
				"abort_time": timestamp.second + random.uniform(-100000000, 0)
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		},
		{
			"distinct_id": distinct_id,
			"event": "blocked_app_attempt",
			"properties": {
				"$screen_density": 2.625,
				"$screen_height": 914,
				"$screen_width": 411,
				"$app_version": "3.0.1",
				"$app_namespace": "com.flipperdevices.busybar",
				"$app_build": 1,
				"$app_name": "BUSY App",
				"$device_manufacturer": "Google",
				"$device_model": "Pixel 8a",
				"$device_name": "akita",
				"$device_type": "Mobile",
				"$os_name": "Android",
				"$os_version": "16",
				"$is_emulator": False,
				"$locale": "en-GB",
				"$user_agent": "Dalvik/2.1.0 (Linux; U; Android 16; Pixel 8a Build/BP3A.250905.014)",
				"$timezone": "Europe/London",
				"$network_wifi": True,
				"$network_bluetooth": False,
				"$network_cellular": False,
				"$network_carrier": "O2 - UK",
				"$lib": "posthog-android",
				"$lib_version": "3.23.0",
				"$is_identified": False,
				"$process_person_profile": False,
				"$session_id": session_id,
				"app_name": "Instagram",
				"app_category": "Social Media",
				"attempt_count": 3
			},
			"timestamp": (timestamp+timedelta(seconds = random.uniform(-100000000, 0))).isoformat(),
			"uuid": uuid4()
		}]
    
class UUIDEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, UUID):
            return obj.hex
        if isinstance(obj, datetime):
            return obj.isoformat()
        return json.JSONEncoder.default(self, obj)

class PosthogBatchUser(FastHttpUser):
    """Locust user that posts batched events to PostHog."""

    host = POSTHOG_HOST
    wait_time = between(POSTHOG_WAIT_MIN_S, POSTHOG_WAIT_MAX_S)

    def on_start(self) -> None:
        self.distinct_id = f"{uuid4()}"

    @task
    def send_batch(self) -> None:
        payload = {
            "api_key": POSTHOG_PROJECT_API_KEY,
            "batch": build_events(f"{self.distinct_id}"),
        }

        payload_json = json.dumps(payload, cls=UUIDEncoder)

        with self.client.post(
            POSTHOG_BATCH_ENDPOINT,
            data=payload_json,
            headers={"Content-Type": "application/json"},
            catch_response=True,
            name="posthog_batch",
        ) as response:
            if response.status_code != 200:
                response.failure(f"Unexpected {response.status_code}: {response.text}")
                return

            # PostHog returns JSON; mark as failure if response is not valid JSON.
            try:
                response.json()
            except ValueError:
                response.failure("Response body is not JSON.")
                return

            response.success()
