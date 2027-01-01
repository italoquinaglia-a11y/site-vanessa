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
function mensagem(r, k) {
  if (!r) return 'Olá, vim pelo site da Vanessa e quero saber da consultoria de raquetes.';
  return `Olá, fiz o teste da raquete no site e saiu a ${RAQUETES[k].nome}. Tempo de jogo: ${rotulo('tempo', r.tempo)}. Na próxima raquete quero: ${rotulo('quer', r.quer)}. Quero saber da consultoria.`;
}
if (typeof module !== 'undefined') module.exports = { RAQUETES, PERGUNTAS, escolher, motivos, cuidado, mensagem };
if (typeof document !== 'undefined') {
  const caixa = document.getElementById('teste'); let passo = 0, resp = {}, atual = null;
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
    const p = PERGUNTAS[passo], h = el('h2', { textContent: p.q, tabIndex: -1 }), op = el('div', { className: 'op' });
    p.op.forEach(([v, t]) => { const b = el('button', { type: 'button', textContent: t }); b.setAttribute('aria-pressed', String(resp[p.id] === v)); b.onclick = () => { resp[p.id] = v; passo++; passo < PERGUNTAS.length ? pergunta(true) : resultado(); }; op.append(b); });
    caixa.className = 'teste'; caixa.replaceChildren(furos(passo), h, op);
    if (passo) { const v = el('button', { className: 'texto', type: 'button', textContent: 'Voltar uma pergunta' }); v.onclick = () => { passo--; pergunta(true); }; caixa.append(v); }
    if (foco) mostrar(h);
  }
  function mostrar(h) { h.focus({ preventScroll: true }); const t = caixa.getBoundingClientRect().top; if (t < 0 || t > innerHeight * .35) caixa.scrollIntoView({ block: 'start' }); }
  function resultado() {
    const k = atual = escolher(resp), q = RAQUETES[k], h = el('h2', { textContent: q.nome, tabIndex: -1 }), dor = resp.braco_dep === 'sim';
    const compra = q.link ? el('div', { className: 'saida' }, el('p', { textContent: 'Gostou dela? Vê o preço e as fotos.' }), ...loja(k, !dor), el('p', { className: 'miudo', textContent: 'Link de afiliada: se tu comprar por ele, eu recebo uma comissão.' })) : '';
    const b = el('button', { className: 'botao' + (dor ? ' cheio' : ''), type: 'button', textContent: 'Quero a consultoria' }), nota = ''; consultoria(b, resp, k); if (!q.link) b.classList.add('cheio');
    const fala = el('div', { className: 'saida' }, el('p', { textContent: dor ? 'Teu braço reclama quase sempre. Antes de comprar, fala comigo na consultoria paga: às vezes o caminho é ajustar a que tu já tem. Se a dor não passa, procura também um médico ou fisioterapeuta.' : 'Esse é o ponto de partida. A raquete certa para o teu jogo eu só defino conversando contigo, na consultoria paga.' }), b, nota);
    const volta = el('button', { className: 'texto', type: 'button', textContent: 'Refazer o teste' }); volta.onclick = () => { passo = 0; resp = {}; pergunta(true); };
    const corr = el('button', { className: 'texto', type: 'button', textContent: 'Mudar a última resposta' }); corr.style.marginRight = '20px'; corr.onclick = () => { passo = PERGUNTAS.length - 1; pergunta(true); };
    if (matchMedia('(min-width:900px)').matches) lado(fonte, '/raquete/quadra.webp', 'Vanessa em quadra de areia');
    caixa.className = 'teste res';
    caixa.replaceChildren(el('p', { className: 'abre-res', textContent: 'Pelo que tu me contou, começa olhando esta:' }), h, el('p', { className: 'frase', textContent: q.frase }), el('h3', { textContent: 'Por que ela' }), el('ul', {}, ...motivos(resp, k).map(m => el('li', { textContent: m }))), el('h3', { textContent: 'Presta atenção' }), el('p', { textContent: cuidado(resp, k), style: 'margin-bottom:18px' }), ...(dor ? [fala, compra] : [compra, fala]), corr, volta);
    mostrar(h);
  }
  const lista = document.getElementById('lista');
  Object.entries(RAQUETES).forEach(([k, q]) => lista.append(el('details', {}, el('summary', {}, el('b', { textContent: q.nome }), el('span', { textContent: q.frase })), el('div', { className: 'corpo' }, el('p', { textContent: q.texto }), el('div', {}, el('h3', { textContent: 'Para quem é' }), el('p', { textContent: q.serve })), el('div', {}, el('h3', { textContent: 'Presta atenção' }), el('p', { textContent: q.cuidado })), ...(q.link ? [el('div', {}, ...loja(k))] : [])))));
  document.querySelectorAll('[data-consultoria]').forEach(b => consultoria(b));
  pergunta(false);
}
