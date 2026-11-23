import json

from typer.testing import CliRunner

from game_library_cli import checks
from game_library_cli.cli import app
from game_library_cli.csv_store import write_csv
from game_library_cli.doctor_reviews import write_review, review_key

runner = CliRunner()


def row(title):
    return {"收录日期": "2026-11-02", "收录来源": "manual", "Gamer520帖子日期": "",
            "可玩平台": "PC", "标题": title, "标签": "", "游戏判断": "", "推荐度": "3",
            "判断理由": "", "来源链接": "", "用户备注": ""}


def test_incremental_checks_never_compare_historical_pairs(monkeypatch):
    rows = [row("Old A"), row("Old B"), row("New C"), row("New D")]
    visited = []
    def similarity(a, b, **kwargs):
        visited.append((a, b))
        return 0
    monkeypatch.setattr(checks, "title_similarity", similarity)
    checks.identity_candidates(rows, {}, targets={2, 3})
    assert len(visited) == 5
    assert ("Old A", "Old B") not in visited
    assert len(set(visited)) == 5


def test_add_batch_requires_review_before_any_write(tmp_path):
    csv = tmp_path / "games.csv"
    reviews = tmp_path / "reviews.json"
    write_csv(csv, [])
    original = csv.read_bytes()
    titles = ["深空梦里人 Citizen Sleeper", "深空梦里人2 Citizen Sleeper 2"]
    payload = json.dumps([{"source": {"type": "manual", "platform": "PC", "title": title},
                           "assessment": {"score": 3, "tags": [], "judgment": "测试", "reason": "测试"}}
                          for title in titles])
    for mode in ("--dry-run", "--yes"):
        result = runner.invoke(app, ["add", "--stdin", mode, "--csv", str(csv), "--reviews", str(reviews)], input=payload)
        assert result.exit_code == 1, result.output
        assert csv.read_bytes() == original
    write_review(reviews, title_a=titles[0], title_b=titles[1], decision="same", reason="别名")
    assert runner.invoke(app, ["add", "--stdin", "--yes", "--csv", str(csv), "--reviews", str(reviews)], input=payload).exit_code == 1
    write_review(reviews, title_a=titles[0], title_b=titles[1], decision="distinct", reason="独立续作")
    result = runner.invoke(app, ["add", "--stdin", "--yes", "--csv", str(csv), "--reviews", str(reviews)], input=payload)
    assert result.exit_code == 0, result.output


def test_validate_basic_selected_and_missing_title(tmp_path):
    csv = tmp_path / "games.csv"
    write_csv(csv, [row("深空梦里人"), row("深空梦里人2"), row("独立冒险")])
    base = ["validate", "--csv", str(csv), "--json", "--reviews", str(tmp_path / "reviews.json")]
    assert runner.invoke(app, base).exit_code == 0
    assert runner.invoke(app, base + ["--title", "独立冒险"]).exit_code == 0
    focused = runner.invoke(app, base + ["--title", "深空梦里人"])
    assert focused.exit_code == 1
    assert json.loads(focused.stdout)["review_required"]
    assert runner.invoke(app, base + ["--title", "不存在"]).exit_code == 1


def test_updates_only_check_changed_identity(tmp_path, monkeypatch):
    csv = tmp_path / "games.csv"
    write_csv(csv, [row("深空梦里人"), row("深空梦里人2"), row("独立冒险")])
    base = ["--csv", str(csv), "--reviews", str(tmp_path / "reviews.json"), "--yes"]
    # Historical ambiguity does not prevent changing a note.
    result = runner.invoke(app, ["update", "--title", "深空梦里人", "--set", "用户备注=wishlist"] + base)
    assert result.exit_code == 0, result.output
    original = csv.read_bytes()
    for command in (
        ["update", "--title", "独立冒险", "--set", "标题=深空梦里人3"],
        ["update-batch", "--stdin"],
    ):
        result = runner.invoke(app, command + base, input=json.dumps([
            {"title": "独立冒险", "set": {"标题": "深空梦里人3"}}]))
        assert result.exit_code == 1, result.output
        assert csv.read_bytes() == original


def test_explicit_same_is_rejected_even_below_similarity_threshold():
    rows = [row("中文译名"), row("English Alias")]
    reviews = {review_key("中文译名", "English Alias"): {"decision": "same"}}
    pending, _ = checks.identity_candidates(rows, reviews, targets={1})
    assert len(pending) == 1


def test_selected_pairs_match_filtered_full_audit():
    rows = [row("深空梦里人"), row("深空梦里人2"), row("深空梦里人3"), row("独立冒险")]
    full, _ = checks.identity_candidates(rows, {})
    selected, _ = checks.identity_candidates(rows, {}, targets={1, 3})
    expected = [item for item in full if any(i["row"] in (3, 5) for i in item["items"])]
    assert selected == expected


def test_similarity_bound_preserves_every_threshold_match():
    """The performance shortcut may discard low scores, never review candidates."""
    from itertools import product
    from game_library_cli.reconcile import title_similarity

    titles = ["", "深空梦里人", "深空梦里人2 Citizen Sleeper 2",
              "Citizen Sleeper", "深空梦里人 正式版", "独立冒险",
              "Game A", "Game B", "AAAA", "AAAB", "天外世界2（The Outer Worlds 2）"]
    for left, right, threshold in product(titles, titles, (0.62, 0.82, 0.94)):
        full = title_similarity(left, right)
        bounded = title_similarity(left, right, min_score=threshold)
        assert (full >= threshold) == (bounded >= threshold)
        if full >= threshold:
            assert bounded == full
