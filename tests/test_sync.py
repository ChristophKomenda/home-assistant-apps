import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from sync_upstream import app_releases, select, version_key


def release(tag, pre=False, draft=False):
    return dict(tag_name=tag, prerelease=pre, draft=draft)

class SelectionTests(unittest.TestCase):
    def test_numeric_order(self):
        self.assertGreater(version_key('0.1.0-rc.10'),version_key('0.1.0-rc.2'))
    def test_stable_wins(self):
        r = [release('v0.1.0-rc.3',True),release('v0.1.0')]
        self.assertEqual(select(r,'v','0.1.0-rc.2',True)[1],'v0.1.0')
    def test_stable_channel(self):
        self.assertIsNone(select([release('v0.2.0-rc.1',True)],'v','0.1.0',True))
    def test_no_draft_downgrade_or_same(self):
        r = [release('v0.1.0-rc.3',True,True),release('v0.1.0-rc.1',True),release('v0.1.0-rc.2',True)]
        self.assertIsNone(select(r,'v','0.1.0-rc.2',True))
    def test_ir_prefix_and_channel(self):
        r = [release('v9.0.0'),release('pironman-ir-v0.3.0-rc.1',True),release('pironman-ir-v0.2.1')]
        self.assertEqual(select(r,'pironman-ir-v','0.2.0',False)[1],'pironman-ir-v0.2.1')
    def test_inconsistent_flag(self):
        self.assertIsNone(select([release('v0.1.0-rc.3')],'v','0.1.0-rc.2',True))

    def test_bitcoin_prerelease_channel(self):
        r = [release('v0.1.0-alpha.2', True),
             release('v0.1.0-alpha.1', True)]
        self.assertEqual(
            select(r, 'v', '0.1.0-alpha.1', True)[1],
            'v0.1.0-alpha.2',
        )

    def test_bitcoin_stable_channel(self):
        r = [release('v0.2.0-alpha.1', True)]
        self.assertIsNone(
            select(r, 'v', '0.1.0', True)
        )


class AppReleaseTests(unittest.TestCase):
    def test_integration_only_releases_are_not_app_updates(self):
        releases = [release('v0.2.0'), release('v0.2.1'),
                    release('v0.2.0-beta.1', True)]
        self.assertIsNone(select(app_releases('bitcoin-node-monitor', releases),
                                 'v', '0.2.0-beta.1', True))

    def test_future_bitcoin_release_is_still_validated(self):
        releases = [release('v0.2.1'), release('v0.2.2')]
        self.assertEqual(select(app_releases('bitcoin-node-monitor', releases),
                                'v', '0.2.0-beta.1', True)[1], 'v0.2.2')

    def test_exclusion_is_scoped_to_bitcoin_app(self):
        releases = [release('v0.2.1')]
        self.assertEqual(list(app_releases('powerline2mqtt', releases)), releases)


class PaginationTests(unittest.TestCase):
    def test_single_page(self):
        from sync_upstream import parse_release_pages

        self.assertEqual(
            parse_release_pages(
                b'[{"tag_name":"v1.0.0"}]'
            ),
            [{"tag_name": "v1.0.0"}],
        )

    def test_multiple_pages(self):
        from sync_upstream import parse_release_pages

        self.assertEqual(
            parse_release_pages(
                b'[{"tag_name":"v1.0.0"}]'
                b'[{"tag_name":"v1.1.0"}]'
            ),
            [
                {"tag_name": "v1.0.0"},
                {"tag_name": "v1.1.0"},
            ],
        )

    def test_empty_page(self):
        from sync_upstream import parse_release_pages

        self.assertEqual(
            parse_release_pages(b"[]"),
            [],
        )

    def test_whitespace_between_pages(self):
        from sync_upstream import parse_release_pages

        self.assertEqual(
            parse_release_pages(
                b" [] " + bytes([10]) + b" [] "
            ),
            [],
        )

    def test_invalid_page(self):
        from sync_upstream import parse_release_pages

        with self.assertRaises(ValueError):
            parse_release_pages(b'{"message":"error"}')

    def test_invalid_entries(self):
        from sync_upstream import parse_release_pages

        with self.assertRaises(ValueError):
            parse_release_pages(b'[1,2,3]')

    def test_truncated_page(self):
        from sync_upstream import parse_release_pages

        with self.assertRaises(ValueError):
            parse_release_pages(b'[{"tag_name":')

    def test_fetch_without_slurp(self):
        from unittest.mock import patch
        from sync_upstream import fetch_releases

        with patch(
            "sync_upstream.run",
            return_value=b'[{"tag_name":"v1.0.0"}]',
        ) as run:
            self.assertEqual(
                fetch_releases("owner/repo"),
                [{"tag_name": "v1.0.0"}],
            )

            run.assert_called_once_with(
                "gh", "api", "--paginate",
                "repos/owner/repo/releases?per_page=100",
            )
