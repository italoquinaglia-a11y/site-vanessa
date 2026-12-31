/* Origem do visitante + rastreio do Google (Vanessa Kreitchmann)
 * - Descobre de onde a pessoa veio (Instagram, YouTube, Google, Facebook, TikTok, site)
 *   e guarda por 30 dias, para a saudação do WhatsApp: "Olá, vim pelo Instagram!".
 * - Diz se o visitante veio de anúncio do Google/YouTube (para pedir o WhatsApp e
 *   permitir que a venda do Formulário volte para o Google Ads como compra).
 * Nada aqui aparece para o visitante além da saudação.
 */
(function () {
  var CHAVE = 'vk_origem', DIAS = 30;
  // Rótulo do "Lead do site" no Google Ads (AW-16849738415/<rótulo>). Vazio = ainda não criado.
  var AW = 'AW-16849738415';
  var AW_LEAD_LABEL = 'L5SDCMGZgcIdEK-1yuI-'; // "Lead site (WhatsApp)", criada em 29/11/2026

  function nomeDe(src) {
    src = (src || '').toLowerCase();
    if (!src) return '';
    if (/youtube|^yt$/.test(src)) return 'YouTube';
    if (/insta|^ig$/.test(src)) return 'Instagram';
    if (/google|adwords|^gads$/.test(src)) return 'Google';
    if (/facebook|^fb$|meta/.test(src)) return 'Instagram'; // campanhas da Meta rodam só no Instagram
    if (/tiktok|^tt$/.test(src)) return 'TikTok';
    if (/whats|wpp|^wa$/.test(src)) return 'WhatsApp';
    return '';
  }

  function detectar() {
    var q = new URLSearchParams(location.search);
    var r = { nome: '', google: false };
    var porUtm = nomeDe(q.get('utm_source'));
    var clickGoogle = q.get('gclid') || q.get('gbraid') || q.get('wbraid');
    if (porUtm) r.nome = porUtm;
    else if (clickGoogle) r.nome = 'Google';
    else if (q.get('fbclid')) r.nome = 'Instagram';
    else {
      var ref = '';
      try { ref = new URL(document.referrer).hostname; } catch (e) {}
      if (ref && ref.indexOf(location.hostname) < 0) {
        if (/youtube|youtu\.be/.test(ref)) r.nome = 'YouTube';
        else if (/instagram/.test(ref)) r.nome = 'Instagram';
        else if (/facebook/.test(ref)) r.nome = 'Facebook';
        else if (/google\./.test(ref)) r.nome = 'Google';
        else if (/tiktok/.test(ref)) r.nome = 'TikTok';
      }
    }
    // Anúncio do Google/YouTube: tem identificador de clique do Google, ou UTM de mídia paga do Google/YouTube
    r.google = !!clickGoogle ||
      ((porUtm === 'Google' || porUtm === 'YouTube') && /cpc|paid|ads|video|demand/.test((q.get('utm_medium') || '').toLowerCase()));
    return r;
  }

  function ler() {
    try {
      var s = JSON.parse(localStorage.getItem(CHAVE) || 'null');
      if (s && Date.now() - s.t < DIAS * 864e5) return s;
    } catch (e) {}
    return null;
  }

  var agora = detectar(), salvo = ler();
  // Última origem conhecida vale (acesso direto não apaga a origem anterior)
  if (agora.nome) {
    salvo = { nome: agora.nome, google: agora.google || !!(salvo && salvo.google && agora.nome === salvo.nome), t: Date.now() };
    try { localStorage.setItem(CHAVE, JSON.stringify(salvo)); } catch (e) {}
  }
  var atual = salvo || { nome: '', google: false };

  function telE164(t) {
    var d = String(t || '').replace(/\D/g, '').replace(/^0+/, '');
    if (d.length === 10 || d.length === 11) d = '55' + d;
    return (d.length === 12 || d.length === 13) && d.indexOf('55') === 0 ? '+' + d : '';
  }

  // Parâmetros brutos da chegada (anúncio, criativo, cliques): guardados por 30 dias e enviados junto com o contato,
  // para o CRM mostrar de onde veio cada lead. Só vale a última chegada que trouxe algum parâmetro.
  var RAW = 'vk_orig_raw', CAMPOS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'anuncio', 'gclid', 'gbraid', 'wbraid', 'fbclid'];
  (function () {
    try {
      var q = new URLSearchParams(location.search), o = {}, tem = false;
      CAMPOS.forEach(function (k) { var v = q.get(k === 'anuncio' ? 'ad_name' : k); if (v) { o[k] = v.slice(0, 100); tem = true; } });
      if (tem) { o.t = Date.now(); localStorage.setItem(RAW, JSON.stringify(o)); }
    } catch (e) {}
  })();
  function detalhe() {
    try {
      var o = JSON.parse(localStorage.getItem(RAW) || 'null');
      if (!o || Date.now() - o.t > DIAS * 864e5) return {};
      delete o.t; return o;
    } catch (e) { return {}; }
  }

  // Mapa nome do anúncio -> página com a capa do vídeo (js/videos.js, gerado por videos.py).
  try { var sv = document.createElement('script'); sv.src = '/js/videos.js'; sv.async = true; (document.head || document.documentElement).appendChild(sv); } catch (e) {}
  // Link da capa do vídeo do anúncio: o WhatsApp mostra a prévia e a Vanessa vê de qual vídeo a pessoa veio.
  function linkVideo() {
    try {
      var nome = String(detalhe().utm_content || '');
      var m = window.VK_VIDEOS || {}, n = nome && (m[nome] || m[nome.slice(0, 100)]);
      if (!n && nome) { for (var k in m) { if (k.slice(0, 100) === nome) { n = m[k]; break; } } }
      return n ? 'https://vanessakreitchmann.com.br/v/' + n + '/' : '';
    } catch (e) { return ''; }
  }

  window.VK = {
    detalhe: detalhe,
    linkVideo: linkVideo,
    origem: function () { return atual.nome || 'site'; },
    // Código curto de onde a pessoa clicou, para separar bio, site e anúncio no WhatsApp:
    // "Olá, vim pelo Instagram (bio)!" / "(anúncio · quiz)". O "vim pelo X" do começo não muda.
    ref: function () {
      var p = location.pathname, pg = 'site';
      if (/^\/links/.test(p)) pg = 'bio';
      else if (/^\/quiz/.test(p)) pg = 'quiz';
      else if (/^\/diagnostico/.test(p)) pg = 'pré-avaliação';
      else if (/^\/conversa/.test(p)) pg = 'chat';
      else if (/^\/fechar/.test(p)) pg = 'página da consultoria';
      var d = detalhe(), pago = /cpc|paid|ads|pago/.test(String(d.utm_medium || '').toLowerCase()) || !!d.anuncio || !!d.gclid || !!d.gbraid || !!d.wbraid;
      return (pago ? 'anúncio · ' : '') + pg;
    },
    saudacao: function () {
      var v = linkVideo();
      return 'Olá, vim pelo ' + (atual.nome || 'site') + ' (' + window.VK.ref() + ')!' + (v ? '\nVi este vídeo: ' + v + '\n' : '');
    },
    // true quando a pessoa chegou por anúncio do Google ou do YouTube
    veioDoGoogle: function () { return !!atual.google; },
    telValido: function (t) { return !!telE164(t); },
    // Lead com telefone: o Google guarda o clique junto com o telefone (conversões otimizadas
    // para leads). Quando a venda entra no Formulário com o mesmo telefone, ela volta como compra.
    leadGoogle: function (tel, nome) {
      var p = telE164(tel);
      try {
        if (p) gtag('set', 'user_data', { phone_number: p });
        if (AW_LEAD_LABEL) gtag('event', 'conversion', { send_to: AW + '/' + AW_LEAD_LABEL });
        gtag('event', 'generate_lead', { origem: atual.nome || 'site' });
      } catch (e) {}
    },
    evento: function (nome, dados) { try { gtag('event', nome, dados || {}); } catch (e) {} }
  };
})();
