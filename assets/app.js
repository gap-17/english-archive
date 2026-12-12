/* 考研英语归档站 · 学习记录与交互
 * 所有进度存于浏览器 localStorage，不上传服务器；支持导出备份。
 * 对任意页面安全降级：只有检测到对应区块才启用相应功能。
 */
(function () {
  'use strict';

  var KEY = 'kaoyan-english-progress-v1';

  function localDate(d) {
    d = d || new Date();
    var m = String(d.getMonth() + 1).padStart(2, '0');
    var day = String(d.getDate()).padStart(2, '0');
    return d.getFullYear() + '-' + m + '-' + day;
  }

  function load() {
    try {
      var s = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (s && s.version === 1 && s.days) return s;
    } catch (e) { /* 损坏数据按空记录处理 */ }
    return { version: 1, days: {} };
  }

  function save(s) {
    try { localStorage.setItem(KEY, JSON.stringify(s)); }
    catch (e) { console.warn('学习记录保存失败', e); }
  }

  function dayRecord(s, date) {
    if (!s.days[date]) s.days[date] = { entries: {}, vocab: {}, exam: {} };
    var r = s.days[date];
    r.entries = r.entries || {};
    r.vocab = r.vocab || {};
    r.exam = r.exam || {};
    return r;
  }

  function pageDate() {
    var m = document.querySelector('h1');
    var text = m ? m.textContent : '';
    var hit = text.match(/(\d{4}-\d{2}-\d{2})/);
    return hit ? hit[1] : null;
  }

  function countTrue(obj) {
    return Object.keys(obj || {}).filter(function (k) { return !!obj[k]; }).length;
  }

  /* ---------- 讲义页：长难句与词汇掌握标记 ---------- */
  function enhanceEntries(date, s) {
    var rec = dayRecord(s, date);
    document.querySelectorAll('.entry').forEach(function (el, i) {
      var key = String(i);
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mark-btn';
      btn.addEventListener('click', function () {
        rec.entries[key] = !rec.entries[key];
        rec.lastActive = localDate();
        save(s);
        apply();
        updateDayProgress(date, s);
        if (document.getElementById('console')) renderConsole(s);
      });
      el.appendChild(btn);
      function apply() {
        var on = !!rec.entries[key];
        btn.textContent = on ? '✓ 已掌握' : '标记掌握';
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        el.classList.toggle('mastered', on);
      }
      apply();
    });
  }

  function enhanceTables(date, s) {
    var rec = dayRecord(s, date);
    document.querySelectorAll('table').forEach(function (table, ti) {
      if (table.dataset.enhanced) return;
      table.dataset.enhanced = '1';
      var head = table.querySelector('thead tr');
      if (head) {
        var th = document.createElement('th');
        th.textContent = '掌握';
        head.appendChild(th);
      }
      table.querySelectorAll('tbody tr').forEach(function (tr) {
        var first = tr.querySelector('td');
        if (!first) return;
        var word = first.textContent.trim();
        if (!word) return;
        var key = ti + ':' + word;
        var td = document.createElement('td');
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'mark-btn';
        btn.addEventListener('click', function () {
          rec.vocab[key] = !rec.vocab[key];
          rec.lastActive = localDate();
          save(s);
          apply();
          updateDayProgress(date, s);
          if (document.getElementById('console')) renderConsole(s);
        });
        td.appendChild(btn);
        tr.appendChild(td);
        function apply() {
          var on = !!rec.vocab[key];
          btn.textContent = on ? '✓ 已掌握' : '标记掌握';
          btn.setAttribute('aria-pressed', on ? 'true' : 'false');
          tr.classList.toggle('mastered', on);
        }
        apply();
      });
    });
  }

  function updateDayProgress(date, s) {
    var holder = document.getElementById('day-progress');
    if (!holder) return;
    var rec = dayRecord(s, date);
    var totalEntries = document.querySelectorAll('.entry').length;
    var totalVocab = document.querySelectorAll('table tbody tr').length;
    var doneEntries = countTrue(rec.entries);
    var doneVocab = countTrue(rec.vocab);
    var total = totalEntries + totalVocab;
    var done = doneEntries + doneVocab;
    var pct = total ? Math.round(done / total * 100) : 0;
    holder.innerHTML =
      '<div class="progress-track"><div class="progress-fill" style="width:' + pct + '%"></div></div>' +
      '<p class="progress-label">长难句 ' + doneEntries + '/' + totalEntries +
      ' · 词汇 ' + doneVocab + '/' + totalVocab + ' · 完成度 <strong>' + pct + '%</strong></p>';
  }

  /* ---------- 真题页：选项作答与正确率 ---------- */
  function enhanceExam(date, s) {
    var rec = dayRecord(s, date);
    var questions = document.querySelectorAll('.question');
    if (!questions.length) return;

    questions.forEach(function (q, i) {
      var key = String(i);
      var list = q.querySelector('.options');
      if (list && !list.querySelector('button')) {
        Array.prototype.slice.call(list.children).forEach(function (li) {
          var m = li.textContent.trim().match(/^([A-D])[.、．]\s*(.*)$/);
          if (!m) return;
          var b = document.createElement('button');
          b.type = 'button';
          b.dataset.opt = m[1];
          b.textContent = li.textContent.trim();
          li.replaceWith(b);
        });
      }
      q.querySelectorAll('.options button').forEach(function (b) {
        b.addEventListener('click', function () {
          q.querySelectorAll('.options button').forEach(function (x) { x.classList.remove('selected'); });
          b.classList.add('selected');
          q.dataset.choice = b.dataset.opt;
        });
      });

      var submit = q.querySelector('.submit-answer');
      if (!submit) {
        submit = document.createElement('button');
        submit.type = 'button';
        submit.className = 'submit-answer';
        submit.textContent = '提交本题';
        q.appendChild(submit);
      }
      submit.addEventListener('click', function () {
        var choice = q.dataset.choice;
        var answer = (q.dataset.answer || '').trim().toUpperCase();
        if (!choice) { submit.textContent = '请先选择一个选项'; return; }
        var ok = choice === answer;
        q.classList.add(ok ? 'answered-right' : 'answered-wrong');
        q.querySelectorAll('.options button').forEach(function (b) {
          if (b.dataset.opt === answer) b.classList.add('correct');
          else if (b.dataset.opt === choice) b.classList.add('wrong');
          b.disabled = true;
        });
        var details = q.querySelector('details');
        if (details) details.open = true;
        rec.exam[key] = ok;
        rec.exam.done = true;
        rec.lastActive = localDate();
        save(s);
        updateExamScore(s);
      });
    });
    updateExamScore(s);
  }

  function updateExamScore(s) {
    var holder = document.getElementById('exam-score');
    if (!holder) return;
    var m = pageDate() || localDate();
    var rec = dayRecord(s, m);
    var qs = document.querySelectorAll('.question');
    var done = 0, correct = 0;
    qs.forEach(function (q, i) {
      if (typeof rec.exam[String(i)] === 'boolean') {
        done++;
        if (rec.exam[String(i)]) correct++;
      }
    });
    holder.textContent = '已作答 ' + done + '/' + qs.length + ' 题 · 正确 ' + correct + ' 题' +
      (done ? '（正确率 ' + Math.round(correct / done * 100) + '%）' : '');
  }

  /* ---------- 首页：学习控制台 ---------- */
  function streakDays(s) {
    var d = new Date();
    if (!s.days[localDate(d)]) d.setDate(d.getDate() - 1);
    var n = 0;
    while (s.days[localDate(d)] && s.days[localDate(d)].lastActive) {
      n++;
      d.setDate(d.getDate() - 1);
    }
    return n;
  }

  function setText(id, value) {
    var el = document.getElementById(id);
    if (el) el.textContent = String(value);
  }

  function renderConsole(s) {
    var all = Object.keys(s.days).map(function (k) { return s.days[k]; });
    var activeDays = all.filter(function (r) { return r.lastActive; }).length;
    var sentences = all.reduce(function (sum, r) { return sum + countTrue(r.entries); }, 0);
    var words = all.reduce(function (sum, r) { return sum + countTrue(r.vocab); }, 0);
    var exams = all.filter(function (r) { return r.exam && r.exam.done; }).length;
    var streak = streakDays(s);
    setText('stat-streak', streak);
    setText('stat-days', activeDays);
    setText('stat-sentences', sentences);
    setText('stat-words', words);
    setText('stat-exams', exams);

    var ring = document.querySelector('.ring');
    if (ring) {
      var t = s.days[localDate()] || {};
      var todayCount = countTrue(t.entries) + countTrue(t.vocab) + (t.exam && t.exam.done ? 1 : 0);
      var pct = Math.min(100, Math.round(todayCount / 20 * 100));
      ring.style.setProperty('--pct', pct);
      var ringLabel = ring.querySelector('span');
      if (ringLabel) ringLabel.textContent = pct + '%';
    }

    var heat = document.getElementById('heatmap');
    if (heat) {
      heat.innerHTML = '';
      for (var i = 34; i >= 0; i--) {
        var d = new Date();
        d.setDate(d.getDate() - i);
        var key = localDate(d);
        var rec = s.days[key];
        var count = rec ? countTrue(rec.entries) + countTrue(rec.vocab) + (rec.exam && rec.exam.done ? 1 : 0) : 0;
        var cell = document.createElement('span');
        cell.className = 'heat-cell';
        cell.dataset.level = count === 0 ? 0 : (count < 5 ? 1 : (count < 15 ? 2 : 3));
        cell.title = key + '：掌握 ' + count + ' 项';
        cell.setAttribute('aria-label', cell.title);
        heat.appendChild(cell);
      }
    }
  }

  function enhanceConsole(s) {
    if (!document.getElementById('console')) return;
    renderConsole(s);

    var search = document.getElementById('search');
    if (search) {
      search.addEventListener('input', function () {
        var q = search.value.trim().toLowerCase();
        document.querySelectorAll('#recent-days .card, #week-index .card, #exam-index .card').forEach(function (card) {
          card.hidden = !!q && card.textContent.toLowerCase().indexOf(q) === -1;
        });
      });
    }

    var exp = document.getElementById('export-progress');
    if (exp) {
      exp.addEventListener('click', function () {
        var blob = new Blob([JSON.stringify(s, null, 2)], { type: 'application/json' });
        var a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = '考研英语学习记录-' + localDate() + '.json';
        a.click();
        URL.revokeObjectURL(a.href);
      });
    }

    var imp = document.getElementById('import-progress');
    var file = document.getElementById('import-file');
    if (imp && file) {
      imp.addEventListener('click', function () { file.click(); });
      file.addEventListener('change', function () {
        var f = file.files && file.files[0];
        if (!f) return;
        var reader = new FileReader();
        reader.onload = function () {
          try {
            var incoming = JSON.parse(reader.result);
            if (!incoming || !incoming.days) throw new Error('格式不正确');
            Object.keys(incoming.days).forEach(function (k) { s.days[k] = incoming.days[k]; });
            save(s);
            renderConsole(s);
            imp.textContent = '导入成功 ✓';
          } catch (e) {
            imp.textContent = '导入失败：' + e.message;
          }
        };
        reader.readAsText(f);
      });
    }
  }

  /* ---------- 启动 ---------- */
  document.addEventListener('DOMContentLoaded', function () {
    var s = load();
    var date = pageDate();
    if (date && document.querySelector('.entry')) {
      enhanceEntries(date, s);
      enhanceTables(date, s);
      updateDayProgress(date, s);
    }
    if (date && document.querySelector('.question')) enhanceExam(date, s);
    enhanceConsole(s);
  });
})();
