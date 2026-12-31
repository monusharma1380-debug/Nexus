import io, os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
import app as n

n.app.config["WTF_CSRF_ENABLED"] = False


def user(email):
    c = n.app.test_client()
    c.post("/signup", data={"email": email, "password": "password123"})
    return c


def test_flow(monkeypatch):
    class Page:
        def extract_text(self): return "Photosynthesis makes food."
    monkeypatch.setattr(n, "PdfReader", lambda f: type("R", (), {"pages": [Page()]})())
    monkeypatch.setattr(n, "ask_ai", lambda s, u: "<b>answer</b>")
    a, b = user("a@x.com"), user("b@x.com")
    assert a.post("/library", data={"file": (io.BytesIO(b"x"), "a.pdf")}).status_code == 302
    data = {"task": "explain", "style": "Simple", "language": "Hindi"}
    assert "Pages used: 1" in a.post("/doc/1/ai", data=data).get_json()["answer"]
    assert b"&lt;b&gt;answer" in a.get("/doc/1").data
    assert b"a.pdf" in a.get("/history").data
    assert b"a.pdf" not in b.get("/history").data
    for u in ["/", "/signin", "/library", "/doc/1", "/history"]:
        assert a.get(u).status_code == 200, u
    assert a.get("/workspace").status_code == 302
    assert b.get("/doc/1").status_code == 404
    assert b.post("/doc/1/ai", data=data).status_code == 404
    assert a.post("/doc/1/delete").status_code == 302
