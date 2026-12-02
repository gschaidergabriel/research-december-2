"""github.py against a fake GitHub (stdlib http.server): default off, token handling, read ops, validation, caching, error mapping. No network."""
import base64
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from omnipool import anbieter as AN
from omnipool import github as GH

TOKEN = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4"


class Fake(BaseHTTPRequestHandler):
    hits = []
    force = None

    def log_message(self, *a):
        pass

    def do_GET(self):
        Fake.hits.append((self.path, self.headers.get("Authorization")))
        if Fake.force:
            return self.out(Fake.force, {"message": "SECRET-UPSTREAM-BODY"})
        p = self.path.split("?")[0]
        if p == "/user":
            return self.out(200, {"login": "octo", "name": None, "public_repos": 3})
        if p == "/repos/o/r":
            return self.out(200, {"name": "r", "full_name": "o/r", "description": None, "private": False, "stargazers_count": 5, "forks_count": 1})
        if p == "/repos/o/r/contents/dir":
            return self.out(200, [{"name": "a.py", "type": "file", "size": 3}, {"name": "sub", "type": "dir", "size": 0}])
        if p == "/repos/o/r/contents/a.py":
            return self.out(200, {"type": "file", "path": "a.py", "sha": "abc", "size": 3, "content": base64.b64encode(b"hi\n").decode()})
        if p == "/repos/o/r/contents/big.txt":
            return self.out(200, {"type": "file", "path": "big.txt", "sha": "x", "size": 300000, "content": ""})
        if p == "/repos/o/r/contents/bin.dat":
            return self.out(200, {"type": "file", "path": "bin.dat", "sha": "x", "size": 4, "content": base64.b64encode(b"\xff\xfe\x00\x01").decode()})
        if p == "/repos/o/r/issues/7":
            return self.out(200, {"number": 7, "title": "t", "state": "open", "body": None, "pull_request": {}, "comments": 2})
        if p == "/search/code":
            return self.out(200, {"total_count": 1, "items": [{"name": "a.py", "path": "a.py", "html_url": "https://x/a.py"}]})
        self.out(404, {})

    def out(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("x-ratelimit-limit", "60")
        self.send_header("x-ratelimit-remaining", "59")
        self.send_header("x-ratelimit-reset", "1")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@pytest.fixture()
def gh(tmp_path, monkeypatch):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setenv("OMNIPOOL_GITHUB_API", "http://127.0.0.1:%d" % srv.server_address[1])
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    monkeypatch.setattr(AN, "DATA", str(tmp_path))
    monkeypatch.setattr(AN, "KEYS", str(tmp_path / "keys-custom.env"))
    GH.CACHE.clear()
    Fake.hits, Fake.force = [], None
    yield GH
    srv.shutdown()


def code(fn, *a):
    with pytest.raises(GH.GithubError) as e:
        fn(*a)
    return e.value.code


def test_default_off_and_needs_token(gh):
    assert code(gh.call, "me") == 403
    gh.enable(True)
    assert code(gh.call, "me") == 403 and Fake.hits == []


def test_token_stored_privately_and_never_returned(gh):
    r = gh.set_token(TOKEN)
    assert set(r) == {"slot", "hash8"} and TOKEN not in json.dumps(r) + json.dumps(gh.status())
    assert oct(os.stat(AN.KEYS).st_mode & 0o777) == "0o600"
    assert gh.status()["token_hash8"] == r["hash8"] and gh.status()["write"] is False
    assert code(gh.set_token, "short") == 400


def test_read_ops(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    assert gh.call("me") == {"login": "octo", "name": "", "public_repos": 3}
    assert gh.call("repo", {"owner": "o", "repo": "r"})["description"] == ""
    assert [x["name"] for x in gh.call("tree", {"owner": "o", "repo": "r", "path": "dir"})] == ["a.py", "sub"]
    assert gh.call("file", {"owner": "o", "repo": "r", "path": "a.py", "ref": "main"})["text"] == "hi\n"
    assert gh.call("issue", {"owner": "o", "repo": "r", "number": 7}) == {"number": 7, "title": "t", "state": "open", "body": "", "pull_request": True, "comments": 2}
    assert gh.call("search_code", {"q": "foo repo:o/r"})["items"][0]["path"] == "a.py"
    assert all(h[1] == "Bearer " + TOKEN for h in Fake.hits)
    assert any(h[0] == "/repos/o/r/contents/a.py?ref=main" for h in Fake.hits)
    assert gh.status()["rate"] == {"limit": 60, "remaining": 59, "reset": 1}


def test_validation_blocks_traversal_and_bad_input(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    for op, a in (("repo", {"owner": "..", "repo": "user"}), ("repo", {"owner": "a/b", "repo": "r"}), ("file", {"owner": "o", "repo": "r", "path": "../x"}),
                  ("file", {"owner": "o", "repo": "r", "path": "/etc"}), ("file", {"owner": "o", "repo": "r"}), ("issue", {"owner": "o", "repo": "r", "number": "7"}),
                  ("issues", {"owner": "o", "repo": "r", "state": "open&x=1"}), ("search_code", {"q": "x" * 300}), ("file", {"owner": "o", "repo": "r", "path": "a", "ref": "a b"})):
        assert code(gh.call, op, a) == 400, (op, a)
    assert code(gh.call, "me", ["not", "a", "dict"]) == 400
    assert Fake.hits == []


def test_file_limits(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    assert code(gh.call, "file", {"owner": "o", "repo": "r", "path": "big.txt"}) == 400
    assert code(gh.call, "file", {"owner": "o", "repo": "r", "path": "bin.dat"}) == 400
    assert code(gh.call, "file", {"owner": "o", "repo": "r", "path": "dir"}) == 400


def test_no_write_ops(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    for op in ("create_issue", "comment", "push", "delete_repo", ""):
        assert code(gh.call, op, {}) == 404


def test_cache_and_off_switch(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    gh.call("me")
    gh.call("me")
    assert len(Fake.hits) == 1
    gh.enable(False)
    assert code(gh.call, "me") == 403


def test_upstream_errors_do_not_leak_body(gh):
    gh.set_token(TOKEN)
    gh.enable(True)
    Fake.force = 403
    with pytest.raises(GH.GithubError) as e:
        gh.call("me")
    assert e.value.code == 502 and "SECRET-UPSTREAM-BODY" not in e.value.message
    Fake.force = None
    assert code(gh.call, "repo", {"owner": "o", "repo": "missing"}) == 404
