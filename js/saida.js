/* Pesquisa de saída (Vanessa Kreitchmann): sem desconto, 1 vez a cada 30 dias, nunca no quiz.
 * Aparece quando a pessoa vai sair (mouse sai pelo topo no computador; no celular, rolagem rápida para cima
 * ou 40 s parada). Teste: abra qualquer página com ?saida=1. Nome e WhatsApp são opcionais e só seguem com
 * o consentimento marcado. Falhas de envio nunca aparecem para a pessoa. */
(function () {
  var URL_LEAD = 'https://central-gestao-teste.italoquinaglia.workers.dev/api/publico/lead-site/vanessa-kreitchmann';
  var CHAVE = 'vk_saida', DIAS = 30, teste = /[?&]saida=1/.test(location.search), mostrada = false;
  function visto() { try { var t = +localStorage.getItem(CHAVE); return t && Date.now() - t < DIAS * 864e5; } catch (e) { return false; } }
  function marcar() { try { localStorage.setItem(CHAVE, String(Date.now())); } catch (e) {} }
  var id = (function () { try { return crypto.randomUUID(); } catch (e) { return ''; } })();
  if (id && !teste) { try { fetch(URL_LEAD.replace('/lead-site/', '/funil-site/'), { method: 'POST', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ id: id, e: 'site_vista' }) }).catch(function () {}); } catch (e) {} }
  if (!teste && visto()) return;
  var OPCOES = ['Ainda estou pesquisando', 'Não sei qual raquete é a ideal para mim', 'Achei o valor alto', 'Fiquei com dúvida sobre como funciona a consultoria', 'Vou decidir depois', 'Outro motivo'];
  var css = '#vks{position:fixed;inset:0;z-index:99999;background:rgba(0,0,0,.6);display:flex;align-items:flex-end;justify-content:center;font-family:Inter,system-ui,sans-serif}' +
    '#vks .f{background:#161616;color:#f5f5f5;width:100%;max-width:480px;border-radius:20px 20px 0 0;padding:22px 18px calc(18px + env(safe-area-inset-bottom));max-height:90vh;overflow:auto;box-shadow:0 -8px 30px rgba(0,0,0,.5)}' +
    '#vks h3{margin:0 0 4px;font-size:18px;font-family:Montserrat,sans-serif}#vks p{margin:0 0 12px;color:#bdbdbd;font-size:14px}' +
    '#vks button.o{display:block;width:100%;text-align:left;background:#242424;border:1.5px solid #333;color:#fff;padding:13px 14px;border-radius:12px;margin:0 0 8px;font-size:15px;cursor:pointer}' +
    '#vks button.o:active{border-color:#3797f0}#vks .x{position:absolute;right:14px;top:10px;background:none;border:0;color:#fff;font-size:30px;cursor:pointer;width:44px;height:44px}' +
    '#vks input[type=text],#vks input[type=tel]{width:100%;box-sizing:border-box;background:#242424;border:1.5px solid #333;color:#fff;border-radius:12px;padding:13px;font-size:16px;margin:0 0 8px}' +
    '#vks label{display:flex;gap:8px;font-size:12.5px;color:#bdbdbd;margin:4px 0 12px;line-height:1.35}#vks .go{width:100%;background:#25d366;color:#04210f;border:0;border-radius:12px;padding:14px;font-weight:700;font-size:16px;cursor:pointer}' +
    '#vks .sk{display:block;width:100%;background:none;border:0;color:#9a9a9a;padding:12px;font-size:14px;cursor:pointer}';
  function enviar(dados) {
    try { fetch(URL_LEAD, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(dados) }).catch(function () {}); } catch (e) {}
  }
  var FUNIL = URL_LEAD.replace('/lead-site/', '/funil-site/');
  function passo(e, v) { try { fetch(FUNIL, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(v ? { id: id, e: e, v: String(v).slice(0, 40) } : { id: id, e: e }) }).catch(function () {}); } catch (x) {} }
  function evento(motivo) { passo('saida_resposta', motivo); try { if (window.gtag) gtag('event', 'exit_survey_answer', { motivo: motivo, pagina: location.pathname }); } catch (e) {} }
  function fechar() { var e = document.getElementById('vks'); if (e) e.remove(); marcar(); }
  function abrir(gatilho) {
    if (mostrada || document.getElementById('vks') || document.querySelector('dialog[open]')) return;
    mostrada = true; passo('saida_aberta');
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var w = document.createElement('div'); w.id = 'vks'; w.setAttribute('role', 'dialog'); w.setAttribute('aria-modal', 'true');
    w.innerHTML = '<div class="f" style="position:relative"><button class="x" aria-label="Fechar">×</button><h3>Antes de ir: o que faltou?</h3><p>Um toque e pronto. Sua resposta me ajuda a melhorar.</p><div id="vks-b"></div></div>';
    document.body.appendChild(w);
    w.addEventListener('click', function (ev) { if (ev.target === w) fechar(); });
    w.querySelector('.x').onclick = fechar;
    var box = document.getElementById('vks-b');
    OPCOES.forEach(function (t) {
      var b = document.createElement('button'); b.className = 'o'; b.textContent = t;
      b.onclick = function () { evento(t); contato(t); };
      box.appendChild(b);
    });
    try { fbq && fbq('trackCustom', 'ExitSurveyShown', { gatilho: gatilho }); } catch (e) {}
  }
  function contato(motivo) {
    var box = document.getElementById('vks-b');
    box.innerHTML = '<p style="color:#f5f5f5;font-size:15px;margin-bottom:10px">Obrigada! Quer que a Vanessa te ajude a escolher a raquete? Deixe seu WhatsApp e ela te responde para tirar suas dúvidas, sem compromisso.</p>' +
      '<input type="text" id="vks-n" placeholder="Seu nome" maxlength="60" autocomplete="given-name"><input type="tel" id="vks-t" placeholder="WhatsApp com DDD" maxlength="20" autocomplete="tel">' +
      '<label><input type="checkbox" id="vks-c"><span>Autorizo a Vanessa Kreitchmann a me chamar no WhatsApp sobre esta dúvida. <a href="/privacidade/" target="_blank" style="color:inherit">Privacidade</a></span></label>' +
      '<button class="go" id="vks-g">Quero ajuda</button><button class="sk" id="vks-s">Agora não</button>';
    document.getElementById('vks-s').onclick = fechar;
    document.getElementById('vks-g').onclick = function () {
      var n = document.getElementById('vks-n').value.trim(), t = document.getElementById('vks-t').value.trim(), c = document.getElementById('vks-c').checked;
      var d = t.replace(/\D/g, '').replace(/^55(?=\d{10,11}$)/, '');
      if (!n || !(d.length === 10 || d.length === 11) || !c) { document.getElementById('vks-g').textContent = 'Preencha nome, WhatsApp e marque a autorização'; return; }
      passo('saida_contato');
      enviar({ id: id, etapa: 'saida', nome: n, tel: t, consentimento: true, origem: 'site', motivo: motivo, orig: (window.VK && window.VK.detalhe) ? window.VK.detalhe() : {} });
      box.innerHTML = '<p style="color:#f5f5f5;font-size:15px">Pronto! Em instantes ela te chama no WhatsApp.</p><button class="sk" id="vks-f">Fechar</button>';
      document.getElementById('vks-f').onclick = fechar;
      marcar();
    };
    marcar();
  }
  // Gatilhos
  var paginas = 0; try { paginas = +sessionStorage.getItem('vk_pg') || 0; sessionStorage.setItem('vk_pg', String(paginas + 1)); } catch (e) {}
  if (teste) { setTimeout(function () { abrir('teste'); }, 300); return; }
  document.addEventListener('mouseout', function (e) { if (!e.relatedTarget && e.clientY <= 0) abrir('mouse'); });
  var maior = 0, ult = 0, t0 = Date.now();
  window.addEventListener('scroll', function () {
    var y = window.scrollY; if (y > maior) maior = y;
    if (maior > 800 && ult - y > 400 && Date.now() - t0 > 8000) abrir('rolagem');
    ult = y;
  }, { passive: true });
  setTimeout(function () { abrir('tempo'); }, 40000);
})();
