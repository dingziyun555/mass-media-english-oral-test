# -*- coding: utf-8 -*-
"""给 sprint_tail.html 注入整句音标渲染 + 朗读按钮"""
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprint_tail.html')
s = io.open(p, encoding='utf-8').read()
if 'IPA-SENT' in s:
    print('already patched'); raise SystemExit

# 1) 数据：加 IPA 表
old = "var SLOTS = DATA.slots, TOPICS = DATA.topics, WORDS = DATA.words, ROUNDS = DATA.rounds;"
assert old in s
new = old + "\nvar IPAMAP = DATA.ipa || {};   // IPA-SENT: 整句音标表"
s = s.replace(old, new, 1)

# 2) 工具函数：取整句音标（按原文精确匹配，失败则按词逐个拼）
old2 = "function speak(text, btn){"
assert old2 in s
new2 = """/* IPA-SENT: 整句音标 */
function ipaOfSentence(text){
  if(!text) return '';
  if(IPAMAP[text]) return IPAMAP[text];
  var plain = String(text).replace(/\u27e6/g,'').replace(/\u27e7/g,'');
  var w = IPAMAP.__w || {};
  var parts = plain.match(/[A-Za-z][A-Za-z'\u2019-]*/g) || [];
  var out = [];
  for(var i=0;i<parts.length;i++){ if(w[parts[i].toLowerCase()]) out.push(w[parts[i].toLowerCase()]); }
  return out.join(' ');
}
function makeIpaRow(text){
  var row = h('div','ln-ipa');
  var ipa = ipaOfSentence(text);
  if(!ipa) return null;
  var sp = h('span','ipa-sent');
  sp.textContent = '/' + ipa + '/';
  row.appendChild(sp);
  var btn = h('button','icon mini no-print');
  btn.innerHTML = ICON_SOUND;
  btn.title = '朗读整句';
  btn.addEventListener('click', function(){ speak(text, btn); });
  row.appendChild(btn);
  return row;
}
""" + old2
s = s.replace(old2, new2, 1)

# 3) 脚本行：加音标
old3 = """      var c = h('div');
      c.innerHTML = l.en;
      row.appendChild(c);"""
assert old3 in s
new3 = """      var c = h('div');
      c.innerHTML = l.en;
      var ipaRow = makeIpaRow(l.plain || '');
      if(ipaRow) c.appendChild(ipaRow);
      row.appendChild(c);"""
s = s.replace(old3, new3, 1)

# 4) 骨架表：加音标
old4 = """    en.innerHTML = '<span class="spk">'+s.spk+'</span>'+s.en;
    td3.appendChild(en);"""
assert old4 in s
new4 = """    en.innerHTML = '<span class="spk">'+s.spk+'</span>'+s.en;
    td3.appendChild(en);
    var ipaRow = makeIpaRow(s.plain || '');
    if(ipaRow) td3.appendChild(ipaRow);"""
s = s.replace(old4, new4, 1)

# 5) 音标开关按钮
old5 = "/* ---------- nav scrollspy ---------- */"
assert old5 in s
new5 = """/* IPA-SENT: 音标显示开关 */
(function(){
  var btn = document.getElementById('btnIpa');
  if(!btn) return;
  var on = LS.get('ipa', 1);
  function apply(){
    document.body.setAttribute('data-ipa', on ? 'on' : 'off');
    btn.classList.toggle('on', !!on);
    btn.textContent = on ? '整句音标' : '音标已关';
  }
  btn.addEventListener('click', function(){ on = !on; LS.set('ipa', on?1:0); apply(); });
  apply();
})();

""" + old5
s = s.replace(old5, new5, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('js patched')
