"use strict";

// GitHub API (認証なし・公開リポジトリのみ) から作品一覧を取得して表示する。
// APIの値をinnerHTMLへ入れず、textContentで組み立ててXSSを避ける。
(function () {
  var API_URL =
    "https://api.github.com/users/oogamiyuta/repos?per_page=100&sort=updated&type=owner";
  var list = document.getElementById("repo-list");
  var status = document.getElementById("repo-status");
  if (!list || !status) return;

  function formatDate(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "";
    return d.toLocaleDateString("ja-JP", {
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
    });
  }

  function render(repos) {
    list.textContent = "";
    repos.forEach(function (repo) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = repo.html_url;
      a.textContent = repo.name;
      li.appendChild(a);

      if (repo.description) {
        var desc = document.createElement("p");
        desc.className = "repo-desc";
        desc.textContent = repo.description;
        li.appendChild(desc);
      }

      var meta = document.createElement("p");
      meta.className = "repo-meta";
      var parts = [];
      if (repo.language) parts.push("言語: " + repo.language);
      var updated = formatDate(repo.updated_at);
      if (updated) parts.push("更新日: " + updated);
      meta.textContent = parts.join(" / ");
      li.appendChild(meta);

      list.appendChild(li);
    });
    status.textContent = repos.length + "件の公開リポジトリを表示しています。";
  }

  fetch(API_URL, { headers: { Accept: "application/vnd.github+json" } })
    .then(function (res) {
      if (!res.ok) throw new Error("GitHub API: " + res.status);
      return res.json();
    })
    .then(function (data) {
      if (!Array.isArray(data)) throw new Error("unexpected response");
      var repos = data.filter(function (repo) {
        return (
          repo &&
          repo.private === false &&
          !repo.fork &&
          !repo.archived &&
          repo.name !== "oogamiyuta.github.io" &&
          typeof repo.html_url === "string" &&
          repo.html_url.indexOf("https://github.com/oogamiyuta/") === 0
        );
      });
      repos.sort(function (a, b) {
        return String(b.updated_at).localeCompare(String(a.updated_at));
      });
      render(repos);
    })
    .catch(function () {
      status.textContent =
        "一覧を取得できませんでした。上のGitHubリポジトリ一覧リンクからご覧ください。";
    });
})();
