// Teste de raquete da Vanessa (aprovado por ela e no ar em 01/01/2027). Reviews saíram do arquivo que ela montou; sem comparar marcas (pedido dela).
// Respostas não são gravadas. Sem link de afiliada (`link` vazio), o botão do Mercado Livre não aparece.
const FONE = '5551989418635';
const medir = (ev, dados) => { try { fbq(ev === 'Contact' ? 'track' : 'trackCustom', ev, dados); } catch (e) {} try { gtag('event', ev === 'Contact' ? 'whatsapp_teste_raquete' : 'clique_mercado_livre', dados || {}); } catch (e) {} };
const RAQUETES = {
  arion: { nome: 'Heroes Arion', frase: 'Resposta seca. Bateu, reagiu.', texto: 'Tem 20 mm e carbono 18K. A bola não fica parada na raquete: encostou, já saiu.', serve: 'Para quem gosta de resposta direta e de sentir a batida.', cuidado: 'Se tu procura conforto, pode achar seca demais.', link: 'https://meli.la/2C1afRD' },
  poison: { nome: 'Poison Bee', frase: 'Rápida, macia e solta bem a bola.', texto: 'É carbono 18K e mesmo assim é macia. Absorve bem o impacto e anda rápido no ataque e na defesa.', serve: 'Para quem quer velocidade sem abrir mão do conforto.', cuidado: 'Se tu tem muita força, pode querer uma que segure mais a bola.', link: 'https://meli.la/1MSoKXS' },
  light: { nome: 'Zeiq Light Black', frase: 'Solta bem a bola e absorve bem o impacto.', texto: 'É macia e tem o ponto doce grande, a parte da raquete em que a bola sai melhor. Ajuda a bola a andar.', serve: 'Para quem já controla e sente falta de aceleração.', cuidado: 'Se tu já tem muita potência, a bola pode sair mais do que tu queria.', link: 'https://meli.la/1q5zcYm' },
  storm: { nome: 'Zeiq Storm', frase: 'Muito precisa, com controle e toque.', texto: 'A bola vai onde tu manda. A resposta é reativa e a velocidade vem do teu braço.', serve: 'Para quem já bate forte e quer dosar o jogo.', cuidado: 'Se a tua bola anda pouco, tu vai precisar fazer mais força.', link: 'https://meli.la/2rrPQVd' },
  henrique: { nome: 'Henrique Medeiros', frase: 'Responde rápido e pede controle do braço.', texto: 'É reativa: a bola volta logo. Quem segura a raquete precisa dosar.', serve: 'Para quem gosta de resposta rápida e já tem técnica para controlar.', cuidado: 'Se tu ainda não controla a aceleração, a bola pode escapar.', link: '' },
  monaco: { nome: 'Minimalist Mônaco', frase: 'Precisa. Acelera conforme o teu braço.', texto: 'A bola volta com menos energia e tu decide quanto quer acelerar.', serve: 'Para quem busca precisão e gosta de mandar na bola.', cuidado: 'Se tu espera que a raquete empurre a bola sozinha, vai estranhar.', link: 'https://meli.la/2Q132kV' },
  proteo: { nome: 'Proteo', frase: 'Solta bem a bola e dá controle.', texto: 'Ela segura e o teu braço manda. Tu acelera mais para a bola andar.', serve: 'Para quem tem muita força e quer dosar.', cuidado: 'Se tu quer que a raquete faça a bola andar por ti, com ela tu vai precisar acelerar mais.', link: 'https://meli.la/2ih1Qsh' },
};
const PERGUNTAS = [
  { id: 'tempo', q: 'Há quanto tempo tu joga?', op: [['novo', 'Comecei agora'], ['ano', 'Menos de 1 ano'], ['tres', 'De 1 a 3 anos'], ['mais', 'Mais de 3 anos']] },
  { id: 'hoje', q: 'O que mais te incomoda na raquete de hoje?', op: [['pouca', 'A bola anda pouco'], ['escapa', 'A bola escapa'], ['seca', 'A batida é dura, seca'], ['boa', 'Nada, só quero trocar'], ['sem', 'Ainda não tenho raquete']] },
  { id: 'braco', q: 'Como é a tua batida?', op: [['muita', 'Bato forte com facilidade'], ['media', 'Nem forte, nem fraca'], ['pouca', 'Faço força e a bola não anda']] },
  { id: 'quer', q: 'O que tu mais quer na próxima?', op: [['soltar', 'Que a bola ande mais'], ['controle', 'Controle, colocar a bola onde quero'], ['conforto', 'Conforto na batida'], ['rapida', 'Resposta rápida']] },
  { id: 'braco_dep', q: 'Depois do jogo, teu braço reclama?', op: [['sim', 'Sim, quase sempre'], ['vezes', 'Às vezes'], ['nao', 'Não']] },
];
// Pontos tirados do que ela escreveu em "pra quem é" e "cuidado se" de cada review.
const PONTOS = {
  tempo: { novo: { light: 2, poison: 1, proteo: 1, arion: -3, henrique: -4, storm: -1, monaco: -1 }, ano: { light: 1, proteo: 1, arion: -1, henrique: -2 }, tres: { henrique: 1 }, mais: { arion: 1, henrique: 1, monaco: 1 } },
  hoje: { pouca: { light: 2, poison: 1, storm: -2, monaco: -2 }, escapa: { storm: 2, monaco: 2, proteo: 1, light: -2, poison: -1, henrique: -3 }, seca: { light: 2, poison: 2, arion: -5, storm: -1 }, boa: {}, sem: {} },
  braco: { muita: { proteo: 3, monaco: 1, storm: 2, arion: 1, light: -6, poison: -1 }, media: { henrique: 1, poison: 1, monaco: 1 }, pouca: { light: 2, poison: 1, storm: -5, monaco: -5, proteo: -1 } },
  quer: { soltar: { light: 3, poison: 2, henrique: 1, proteo: 2 }, controle: { storm: 4, monaco: 4, proteo: 3 }, conforto: { light: 4, poison: 4 }, rapida: { poison: 3, arion: 3, henrique: 3, storm: 1 } },
  braco_dep: { sim: { light: 2, poison: 2, arion: -6, henrique: -2 }, vezes: { light: 1, poison: 1, arion: -3 }, nao: { arion: 1 } },
};
const PORQUE = {
  pouca: { light: 'Tua bola anda pouco, e essa ajuda a bola a sair.', poison: 'Tua bola anda pouco, e essa solta bem.', proteo: 'Tua bola anda pouco, e essa solta bem sem perder controle.', henrique: 'Tua bola anda pouco, e essa responde rápido.' },
  escapa: { storm: 'Tua bola escapa, e essa é muito precisa.', monaco: 'Tua bola escapa, e nessa ela volta com menos energia.', proteo: 'Tua bola escapa, e essa te dá controle.' },
  seca: { light: 'Tua raquete de hoje é seca, e essa é macia.', poison: 'Tua raquete de hoje é seca, e essa é macia.' },
  muita: { proteo: 'Tu bate forte, e essa ajuda a segurar a bola.', storm: 'Tu bate forte, então a velocidade já vem do teu braço.', monaco: 'Tu bate forte, e essa acelera conforme o teu braço.', arion: 'Tu bate forte, e essa responde na hora.' },
  pouca_b: { light: 'Tu faz força e a bola não anda. O ponto doce grande ajuda.', poison: 'Tu faz força e a bola não anda. Essa é rápida e solta bem.' },
  soltar: { light: 'Tu quer que a bola ande mais, e é o ponto forte dela.', poison: 'Tu quer que a bola ande mais, e ela solta bem.', proteo: 'Tu quer que a bola ande mais, e ela solta bem.', henrique: 'Tu quer que a bola ande mais, e ela responde rápido.' },
  controle: { storm: 'Tu quer controle, e é o ponto forte dela.', monaco: 'Tu quer controle, e ela é precisa.', proteo: 'Tu quer controle, e ela segura bem.' },
  conforto: { light: 'Tu quer conforto, e ela absorve bem o impacto.', poison: 'Tu quer conforto, e ela é macia e absorve bem o impacto.' },
  rapida: { poison: 'Tu quer resposta rápida, e ela anda rápido no ataque e na defesa.', arion: 'Tu quer resposta rápida, e nela a bola encostou e já saiu.', henrique: 'Tu quer resposta rápida, e ela é reativa.', storm: 'Tu quer resposta rápida, e ela é reativa.' },
  novo: { light: 'Tu está começando, e uma raquete macia facilita.', poison: 'Tu está começando, e uma raquete macia facilita.' },
};
// Só entra na disputa a raquete que entrega o que a pessoa pediu para a próxima.
const SERVE = { soltar: ['light', 'poison', 'proteo', 'henrique'], controle: ['storm', 'monaco', 'proteo'], conforto: ['light', 'poison'], rapida: ['poison', 'henrique', 'arion', 'storm'] };
const ORDEM = ['light', 'henrique', 'storm', 'poison', 'monaco', 'arion', 'proteo'];
function escolher(r) {
  const p = Object.fromEntries(ORDEM.map(k => [k, 0]));
  for (const { id } of PERGUNTAS) for (const [k, v] of Object.entries(PONTOS[id][r[id]] || {})) p[k] += v;
  // Braço que reclama sempre: ela manda olhar a absorção primeiro.
  const vale = r.braco_dep === 'sim' ? SERVE.conforto : SERVE[r.quer];
  return ORDEM.filter(k => vale.includes(k)).reduce((a, b) => p[b] > p[a] ? b : a);
}
function motivos(r, k) {
  if (r.braco_dep === 'sim') return ['Teu braço reclama, então comecei pelas que absorvem bem o impacto.', ...(r.quer === 'conforto' ? [] : [PORQUE[r.quer]?.[k]]), PORQUE[r.hoje === 'seca' ? 'seca' : r.tempo]?.[k]].filter(Boolean);
  const chaves = [r.quer, r.braco === 'pouca' ? 'pouca_b' : r.braco, r.hoje === 'pouca' && r.braco === 'pouca' ? '' : r.hoje, r.tempo];
  const m = chaves.map(c => PORQUE[c]?.[k]).filter(Boolean).slice(0, 3);
  return m.length ? m : [RAQUETES[k].serve];
}
// O aviso fala com quem respondeu, não com um jogador qualquer.
function cuidado(r, k) {
  if (r.quer === 'controle' && r.braco_dep === 'sim') return 'Tu quer controle, e essa solta bem a bola: vai ter que dosar o braço. Fala comigo antes de comprar.';
  if (r.quer === 'controle' && r.braco === 'pouca' && k === 'proteo') return 'Tu quer controle, mas a tua bola anda pouco. Com essa tu vai precisar acelerar mais. Fala comigo antes de comprar.';
  if (r.hoje === 'escapa' && ['light', 'poison', 'henrique'].includes(k)) return 'Tua bola escapa hoje. Essa solta bastante, então vai dosando o braço.';
  if (r.braco === 'muita' && ['light', 'poison'].includes(k)) return 'Tu bate forte. Com ela, vai ter que dosar mais o braço.';
  return RAQUETES[k].cuidado;
}
function rotulo(id, v) { return PERGUNTAS.find(p => p.id === id).op.find(o => o[0] === v)[1].toLowerCase(); }
// Versão com contato (/minha-raquete/): leva todas as respostas, para ninguém perguntar de novo no WhatsApp.
function mensagemCompleta(r, k, pedido, oi) {
  return `${oi || 'Olá!'} Fiz o teste da raquete no site.\n• Raquete que saiu: ${RAQUETES[k].nome}\n• Jogo há: ${rotulo('tempo', r.tempo)}\n• Na raquete de hoje: ${rotulo('hoje', r.hoje)}\n• Minha batida: ${rotulo('braco', r.braco)}\n• Na próxima quero: ${rotulo('quer', r.quer)}\n• Braço reclama depois do jogo: ${rotulo('braco_dep', r.braco_dep)}\n\n${pedido}`;
}
const telOk = t => { const d = String(t).replace(/\D/g, '').replace(/^55(?=\d{10,11}$)/, ''); return (d.length === 11 && d[2] === '9' || d.length === 10) && d.slice(0, 2) >= '11' && !/^(\d)\1+$/.test(d); };
function mensagem(r, k) {
  if (!r) return 'Olá, vim pelo site da Vanessa e quero saber da consultoria de raquetes.';
  return `Olá, fiz o teste da raquete no site e saiu a ${RAQUETES[k].nome}. Tempo de jogo: ${rotulo('tempo', r.tempo)}. Na próxima raquete quero: ${rotulo('quer', r.quer)}. Quero saber da consultoria.`;
}
if (typeof module !== 'undefined') module.exports = { RAQUETES, PERGUNTAS, escolher, motivos, cuidado, mensagem, mensagemCompleta, telOk };
if (typeof document !== 'undefined') {
  const caixa = document.getElementById('teste'); let passo = 0, resp = {}, atual = null;
  // Só em /minha-raquete/ (body data-contato): pede o WhatsApp depois da 1ª pergunta. Quem para no meio recebe o "oi" da Central em 10 min.
  const CONTATO = document.body.dataset.contato === '1'; let contatoVisto = false, pessoa = null;
  const V = window.VK || {}, LEAD = 'https://central-gestao-teste.italoquinaglia.workers.dev/api/publico/lead-site/vanessa-kreitchmann';
  const VISITA = (() => { try { const g = localStorage.getItem('vk_visita'); if (/^[0-9a-f-]{36}$/.test(g || '')) return g; const n = crypto.randomUUID(); localStorage.setItem('vk_visita', n); return n; } catch (e) { try { return crypto.randomUUID(); } catch (x) { return ''; } } })();
  const postar = async (url, d) => { try { const r = await fetch(url, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(d) }); return r.status === 204; } catch (e) { return false; } };
  // Contadores diag_b_*: livres desde 16/12/2026, usados aqui para não misturar com o /quiz/.
  const contar = (e, v) => { if (CONTATO && VISITA) postar(LEAD.replace('/lead-site/', '/funil-site/'), v ? { id: VISITA, e, v } : { id: VISITA, e }); };
  const guardar = etapa => { if (pessoa && VISITA) return postar(LEAD, { id: VISITA, etapa, nome: pessoa.nome, tel: pessoa.tel, consentimento: true, origem: V.origem ? V.origem() : 'site', orig: V.detalhe ? V.detalhe() : {} }); };
  const abrirWhats = pedido => { medir('Contact'); contar('diag_b_agendar'); guardar('concluiu'); window.open(`https://wa.me/${FONE}?text=${encodeURIComponent(mensagemCompleta(resp, atual, pedido, V.saudacao && V.saudacao()))}`, '_blank', 'noopener'); };
  const el = (tag, props = {}, ...filhos) => { const e = Object.assign(document.createElement(tag), props); e.append(...filhos); return e; };
  const loja = (k, cheio) => {
    const b = el('button', { className: 'botao' + (cheio ? ' cheio' : ''), type: 'button', textContent: 'Ver no Mercado Livre' });
    b.onclick = () => { medir('CliqueMercadoLivre', { raquete: RAQUETES[k].nome }); window.open(RAQUETES[k].link, '_blank', 'noopener'); };
    return [b];
  };
  const consultoria = (b, r, k) => { b.onclick = () => { medir('Contact'); window.open(`https://wa.me/${FONE}?text=${encodeURIComponent(mensagem(r, k))}`, '_blank', 'noopener'); }; };
  function furos(n) {
    const d = el('div', { className: 'furos' }); PERGUNTAS.forEach((_, i) => { const f = el('i', { className: i < n ? 'ok' : '' }); f.setAttribute('aria-hidden', 'true'); d.append(f); });
    d.append(el('span', { textContent: `Pergunta ${passo + 1} de ${PERGUNTAS.length}` })); return d;
  }
  const lado = (fonte, foto, alt) => { fonte.srcset = foto; const i = fonte.parentElement.querySelector('img'); i.alt = alt; };
  const fonte = document.querySelector('.abre source'), PAREDE = [fonte.srcset, fonte.parentElement.querySelector('img').alt];
  function pergunta(foco) {
    lado(fonte, ...PAREDE);
    atual = null;
    const p = PERGUNTAS[passo], h = el('h2', { textContent: p.q, tabIndex: -1 }), op = el('div', { className: 'op' });
    p.op.forEach(([v, t]) => { const b = el('button', { type: 'button', textContent: t }); b.setAttribute('aria-pressed', String(resp[p.id] === v)); b.onclick = () => { resp[p.id] = v; passo++; if (passo === 1) contar('diag_b_inicio'); CONTATO && !contatoVisto ? contato() : passo < PERGUNTAS.length ? pergunta(true) : resultado(); }; op.append(b); });
    caixa.className = 'teste'; caixa.replaceChildren(furos(passo), h, op);
    if (passo) { const v = el('button', { className: 'texto', type: 'button', textContent: 'Voltar uma pergunta' }); v.onclick = () => { passo--; pergunta(true); }; caixa.append(v); }
    if (foco) mostrar(h);
  }
  function contato() {
    const h = el('h2', { textContent: 'Se a gente se perder, onde eu te acho?', tabIndex: -1 }), erro = el('p', { className: 'erro', id: 'erro-contato' }); erro.setAttribute('role', 'alert');
    const campo = (rot, props) => { const i = el('input', props); return [el('label', { htmlFor: props.id, textContent: rot }), i, i]; };
    const [ln, , nome] = campo('Teu nome', { id: 'c-nome', type: 'text', maxLength: 60, autocomplete: 'given-name' });
    const [lt, , tel] = campo('WhatsApp com DDD', { id: 'c-tel', type: 'tel', maxLength: 20, autocomplete: 'tel', inputMode: 'tel' });
    const seguir = () => { contatoVisto = true; pergunta(true); };
    const aceita = el('input', { id: 'c-aceita', type: 'checkbox' });
    aceita.style.cssText = 'width:22px;min-height:22px;height:22px;vertical-align:middle;margin:0 8px 4px 0';
    const termo = el('label', { htmlFor: aceita.id }, aceita, 'Autorizo a equipe da Vanessa a me chamar pelo WhatsApp sobre a escolha da raquete e a consultoria paga, mesmo se eu parar o teste.');
    const f = el('form', { className: 'contato', noValidate: true }, ln, nome, lt, tel, termo, erro, el('button', { className: 'botao cheio', type: 'submit', textContent: 'Continuar o teste' }));
    f.onsubmit = async e => {
      e.preventDefault(); if (pessoa) return; const n = nome.value.trim(), bom = telOk(tel.value); [nome, tel, aceita].forEach(i => i.removeAttribute('aria-invalid'));
      const ruim = !n ? nome : !bom ? tel : null;
      if (ruim) { erro.textContent = !n ? 'Escreve teu nome para eu saber com quem falo.' : 'Confere o número: DDD e mais 8 ou 9 dígitos.'; ruim.setAttribute('aria-invalid', 'true'); ruim.setAttribute('aria-describedby', 'erro-contato'); ruim.focus(); return; }
      if (!aceita.checked) {
        erro.textContent = 'Marca a autorização ou continua sem deixar o número.';
        aceita.setAttribute('aria-invalid', 'true'); aceita.setAttribute('aria-describedby', erro.id); aceita.focus(); return;
      }
      pessoa = { nome: n, tel: tel.value.trim() };
      const salvo = guardar('quiz');
      seguir();
      if (!await salvo) {
        pessoa = null;
        caixa.prepend(el('p', { role: 'status', textContent: 'Não consegui confirmar teu contato. Tu pode seguir o teste e chamar a equipe no resultado.' }));
        return;
      }
      contar('diag_b_whats');
      try { fbq('track', 'Lead', { content_name: 'teste_raquete' }); } catch (x) {}
      try { V.leadGoogle?.('', ''); } catch (x) {} // O aceite cobre contato no WhatsApp, sem repasse do número.
    };
    const pula = el('button', { className: 'texto', type: 'button', textContent: 'Continuar sem deixar o número' }); pula.onclick = seguir;
    const aviso = el('p', { className: 'miudo' }, 'O contato é opcional. ', el('a', { href: '/privacidade/', target: '_blank', rel: 'noopener', textContent: 'Privacidade' }));
    caixa.className = 'teste'; caixa.replaceChildren(h, el('p', { className: 'sub', textContent: 'Faltam 4 perguntas. Se tu quiser, a gente pode terminar pelo WhatsApp.' }), f, aviso, pula); mostrar(h);
  }
  // Quem não quer a consultoria diz o motivo com um toque e recebe a saída que combina com ele.
  function saidaSemConsultoria(k) {
    const q = RAQUETES[k], area = el('div', { className: 'saida' }), h = el('h3', { textContent: 'O que pesou?', tabIndex: -1 });
    const compra = t => q.link ? [el('p', { textContent: t }), ...loja(k, true), el('p', { className: 'miudo', textContent: 'Link de afiliada: se tu comprar por ele, eu recebo uma comissão.' })] : [el('p', { textContent: 'Essa eu não tenho com link agora. Me chama que eu te digo onde olhar.' }), zap('Falar no WhatsApp', 'Quero saber onde encontrar essa raquete.')];
    const zap = (t, pedido) => { const b = el('button', { className: 'botao cheio', type: 'button', textContent: t }); b.onclick = () => abrirWhats(pedido); return b; };
    const OP = [
      ['Achei que ia sair caro', () => [el('p', { textContent: 'Tem uma versão mais curta, por áudio e mensagem, sem videochamada. Ela também é paga e custa menos.' }), zap('Saber da versão mais curta', 'Quero saber da consultoria Express, por áudio e mensagem.')]],
      ['Fiquei com dúvida', () => [el('p', { textContent: 'Pergunta direto. Tuas respostas já vão junto.' }), zap('Tirar minha dúvida', 'Fiquei com uma dúvida sobre a consultoria: ')]],
      ['Só quero comprar a raquete', () => compra('Então começa por ela. Vê o preço e as fotos.')],
      ['Quero pensar mais', () => compra('Sem pressa. Enquanto isso, dá uma olhada nela.')],
    ];
    const op = el('div', { className: 'op' }); OP.forEach(([t, f]) => { const b = el('button', { type: 'button', textContent: t }); b.onclick = () => { contar('saida_resposta', t); caixa.querySelector('.saida > .botao.cheio')?.classList.remove('cheio'); const r = el('div', { tabIndex: -1 }, ...f()); area.replaceChildren(r); r.focus({ preventScroll: true }); area.scrollIntoView({ block: 'nearest' }); }; op.append(b); });
    area.append(h, op); return [area, h];
  }
  function mostrar(h) { h.focus({ preventScroll: true }); const t = caixa.getBoundingClientRect().top; if (t < 0 || t > innerHeight * .35) caixa.scrollIntoView({ block: 'start' }); }
  function resultado() {
    const k = atual = escolher(resp), q = RAQUETES[k], h = el('h2', { textContent: q.nome, tabIndex: -1 }), dor = resp.braco_dep === 'sim';
    const compra = q.link ? el('div', { className: 'saida' }, el('p', { textContent: 'Gostou dela? Vê o preço e as fotos.' }), ...loja(k, !dor), el('p', { className: 'miudo', textContent: 'Link de afiliada: se tu comprar por ele, eu recebo uma comissão.' })) : '';
    const b = el('button', { className: 'botao' + (dor ? ' cheio' : ''), type: 'button', textContent: 'Quero a consultoria' }), nota = ''; consultoria(b, resp, k); if (!q.link) b.classList.add('cheio');
    const fala = el('div', { className: 'saida' }, el('p', { textContent: dor ? 'Teu braço reclama quase sempre. Antes de comprar, fala comigo na consultoria paga: às vezes o caminho é ajustar a que tu já tem. Se a dor não passa, procura também um médico ou fisioterapeuta.' : 'Esse é o ponto de partida. A raquete certa para o teu jogo eu só defino conversando contigo, na consultoria paga.' }), b, nota);
    const volta = el('button', { className: 'texto', type: 'button', textContent: 'Refazer o teste' }); volta.onclick = () => { passo = 0; resp = {}; atual = null; pergunta(true); };
    const corr = el('button', { className: 'texto', type: 'button', textContent: 'Mudar a última resposta' }); corr.style.marginRight = '20px'; corr.onclick = () => { passo = PERGUNTAS.length - 1; pergunta(true); };
    if (matchMedia('(min-width:900px)').matches) lado(fonte, '/raquete/quadra.webp', 'Vanessa em quadra de areia');
    if (CONTATO) {
      b.className = 'botao cheio'; b.onclick = () => abrirWhats('Quero saber da consultoria.'); fala.querySelector('p').textContent = dor ? 'Teu braço reclama quase sempre. Antes de gastar, fala comigo na consultoria paga: às vezes o caminho é ajustar a que tu já tem. Se a dor não passa, procura também um médico ou fisioterapeuta.' : 'Esse é o ponto de partida. Na consultoria, que é paga, a gente conversa por vídeo e eu defino peso, balance e espessura para o teu jogo.';
      const nao = el('button', { className: 'texto', type: 'button', textContent: 'Agora não quero a consultoria' }); nao.onclick = () => {
        if (VISITA) {
          const recusar = () => postar(LEAD.replace('/lead-site/', '/funil-site/'), { id: VISITA, e: 'diag_b_recusa' });
          const aviso = el('p', { role: 'status', className: 'miudo' });
          const tentar = async () => {
            aviso.textContent = 'Salvando tua escolha…';
            if (await recusar()) { aviso.textContent = 'Não vamos te chamar para retomar este teste.'; return; }
            const repetir = el('button', { type: 'button', className: 'texto', textContent: 'Tentar de novo' });
            repetir.onclick = tentar;
            aviso.replaceChildren('Não consegui confirmar a pausa do contato. ', repetir);
          };
          fala.append(aviso); tentar();
        }
        const [a, t] = saidaSemConsultoria(k); nao.replaceWith(a); t.focus({ preventScroll: true }); a.scrollIntoView({ block: 'nearest' }); }; fala.append(nao);
    }
    caixa.className = 'teste res';
    caixa.replaceChildren(el('p', { className: 'abre-res', textContent: 'Pelo que tu me contou, começa olhando esta:' }), h, el('p', { className: 'frase', textContent: q.frase }), el('h3', { textContent: 'Por que ela' }), el('ul', {}, ...motivos(resp, k).map(m => el('li', { textContent: m }))), el('h3', { textContent: 'Presta atenção' }), el('p', { textContent: cuidado(resp, k), style: 'margin-bottom:18px' }), ...(CONTATO ? [fala] : dor ? [fala, compra] : [compra, fala]), corr, volta);
    mostrar(h);
  }
  const lista = document.getElementById('lista');
  Object.entries(RAQUETES).forEach(([k, q]) => lista.append(el('details', {}, el('summary', {}, el('b', { textContent: q.nome }), el('span', { textContent: q.frase })), el('div', { className: 'corpo' }, el('p', { textContent: q.texto }), el('div', {}, el('h3', { textContent: 'Para quem é' }), el('p', { textContent: q.serve })), el('div', {}, el('h3', { textContent: 'Presta atenção' }), el('p', { textContent: q.cuidado })), ...(q.link && !CONTATO ? [el('div', {}, ...loja(k))] : [])))));
  document.querySelectorAll('[data-consultoria]').forEach(b => {
    consultoria(b); if (!CONTATO) return;
    const semTeste = b.onclick; b.onclick = () => { if (atual) return abrirWhats('Quero saber da consultoria.'); contar('diag_b_agendar'); guardar('concluiu'); semTeste(); };
  });
  pergunta(false);
}
