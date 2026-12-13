import unittest
from formbricks_jev import classify
from unittest.mock import patch
from tempfile import TemporaryDirectory
import json
from pathlib import Path
class Contract(unittest.TestCase):
    def test_blank_feedback_is_saved_for_review_without_calling_the_judge(self):
        class Judge:
            def decide(self, value): raise AssertionError("provider called")
        body = json.dumps({'type':'feedback_record.created','data':{'value_text':' '}})
        with TemporaryDirectory() as root, patch('formbricks_jev.Webhook'):
            args=dict(secret='fixture',db_path=Path(root)/'events.db',question='fixture',client=Judge())
            result=classify(body,{'webhook-id':'test'},**args)
            self.assertEqual(result['route'],'review')
            self.assertEqual(classify(body,{'webhook-id':'test'},**args)['status'],'duplicate')
