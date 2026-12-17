import json
import unittest
from unittest.mock import Mock, patch

import requests

from worldquant.brain_client import BASE, BrainClient, BrainError, retry_seconds


def response(status=200, data=None, headers=None):
    result = requests.Response()
    result.status_code = status
    result.headers.update(headers or {})
    result._content = b"" if data is None else json.dumps(data).encode()
    return result


class ClientTests(unittest.TestCase):
    def setUp(self):
        patcher = patch('worldquant.brain_client.SUBMISSION_PAUSE')
        self.pause = patcher.start()
        self.pause.exists.return_value = False
        self.addCleanup(patcher.stop)

    def test_paused_submission_never_reaches_network(self):
        self.pause.exists.return_value = True
        client, session = self.client()
        with self.assertRaisesRegex(BrainError, '暂停'):
            client._request('POST', '/alphas/a1/submit')
        session.request.assert_not_called()

    def test_scoped_submission_does_not_unpause_other_alphas(self):
        self.pause.exists.return_value = True
        session = Mock()
        session.request.return_value = response(201)
        client = BrainClient('test', 'test', session=session, submission_allowlist=['a1'])
        client._request('POST', '/alphas/a1/submit')
        with self.assertRaisesRegex(BrainError, '暂停'):
            client._request('POST', '/alphas/a2/submit')
        self.assertEqual(session.request.call_count, 1)

    def client(self, *responses, timeout=20):
        session = Mock()
        session.request.side_effect = responses
        now = [0.0]
        self.events = []
        client = BrainClient("test", "test", session=session, timeout=timeout,
                             clock=lambda: now[0], sleep=lambda n: now.__setitem__(0, now[0] + n),
                             event=self.events.append)
        return client, session

    def test_simulation_waits_for_alpha(self):
        client, session = self.client(
            response(201, headers={"Location": "/simulations/s1"}),
            response(data={"status": "RUNNING"}),
            response(data={"status": "COMPLETE", "alpha": "a1"}),
            response(data={"id": "a1"}),
        )
        self.assertEqual(client.simulate("rank(close)")["id"], "a1")
        self.assertEqual(self.events[0]["progress_url"], BASE + "/simulations/s1")

    def test_error_with_retry_header_is_failure(self):
        client, _ = self.client(response(data={"status": "ERROR"}, headers={"Retry-After": "5"}))
        with self.assertRaises(BrainError):
            client.wait_simulation("/simulations/s1")

    def test_submit_requires_actual_active(self):
        pending = {"id": "a1", "status": "UNSUBMITTED", "is": {"checks": [{"name": "SHARPE", "result": "PASS"}]}}
        client, _ = self.client(
            response(data=pending), response(201), response(202), response(data=pending),
            response(200), response(data={"id": "a1", "status": "ACTIVE"}),
        )
        self.assertEqual(client.submit("a1")["status"], "ACTIVE")
        self.assertEqual(self.events[-1]["event"], "submission_active")

    def test_failed_check_prevents_post(self):
        client, session = self.client(response(data={"is": {"checks": [{"name": "LOW_FITNESS", "result": "FAIL"}]}}))
        with self.assertRaises(BrainError):
            client.submit("a1")
        self.assertEqual(session.request.call_count, 1)

    def test_post_timeout_not_retried(self):
        client, session = self.client(requests.Timeout())
        with self.assertRaises(BrainError):
            client.simulate("rank(close)")
        self.assertEqual(session.request.call_count, 1)

    def test_rate_limit_retries(self):
        client, session = self.client(response(429, headers={"Retry-After": "0.5"}), response(data={"id": "a1"}))
        self.assertEqual(client.get_alpha("a1")["id"], "a1")
        self.assertEqual(session.request.call_count, 2)

    def test_polling_is_bounded(self):
        client, _ = self.client(response(headers={"Retry-After": "10"}), timeout=1)
        with self.assertRaises(BrainError):
            client.wait_simulation("/simulations/s1")

    def test_foreign_origin_rejected(self):
        client, session = self.client()
        with self.assertRaises(BrainError):
            client.wait_simulation("https://example.com/task")
        session.request.assert_not_called()

    def test_submission_failure(self):
        client, _ = self.client(response(data={"checks": [{"name": "SELF_CORRELATION", "result": "FAIL"}]}), response(data={"status": "UNSUBMITTED"}))
        with self.assertRaises(BrainError):
            client.wait_submission("a1")

    def test_retry_header(self):
        self.assertEqual(retry_seconds("0.25"), 0.25)
        self.assertEqual(retry_seconds("bad"), 3)
        self.assertEqual(retry_seconds("nan"), 3)

    def test_submission_403_preserves_check_failure(self):
        client, _ = self.client(response(403, data={"is": {"checks": [{"name": "LOW_FITNESS", "result": "FAIL"}]}}))
        with self.assertRaisesRegex(BrainError, 'LOW_FITNESS'):
            client._request('POST', '/alphas/a1/submit')


if __name__ == "__main__":
    unittest.main()
