"""Conteúdo dos guias técnicos do blog (SEO + GEO) da Vanessa Kreitchmann.
Importado por build.py para gerar /blog/, /blog/<slug>/, sitemap.xml e llms.txt.
"""

DATE_PUB = "2026-12-18"

POSTS = [
    {
        "slug": "como-escolher-raquete-beach-tennis",
        "tag": "Guia completo",
        "tempo": "6 min de leitura",
        "title": "Como escolher raquete de Beach Tennis: guia completo por categoria",
        "meta_title": "Como escolher raquete de Beach Tennis (Iniciante, D, C, B e A) | Vanessa Kreitchmann",
        "desc": "Guia técnico independente para escolher sua raquete de Beach Tennis por categoria, peso, balance, EVA e face — sem cair em modinha de quadra.",
        "resumo": "A raquete de Beach Tennis ideal depende de quatro variáveis combinadas: peso (geralmente entre 315g e 345g), ponto de equilíbrio (balance), dureza do núcleo (EVA) e material da face (fibra de vidro ou carbono 3K, 12K, 18K). Não existe 'melhor raquete universal': o modelo que ajuda um jogador de categoria A pode travar ou machucar um jogador iniciante ou categoria D.",
        "tabela": {
            "cols": ["Perfil / Categoria", "Prioridade principal", "Tendência de face", "Tendência de núcleo (EVA)"],
            "rows": [
                ["Iniciante", "Conforto, ponto doce amplo e controle fácil", "Fibra de vidro ou carbono 3K mais flexível", "EVA Soft / Extra Soft"],
                ["Categoria D", "Regularidade, saída de bola previsível e proteção do braço", "Carbono 3K ou híbrida com boa absorção", "EVA Soft"],
                ["Categoria C", "Equilíbrio entre controle na defesa e potência no ataque", "Carbono 3K ou 12K conforme rigidez do molde", "EVA Soft a Medium"],
                ["Categoria B / A", "Precisão em alta velocidade, resposta rápida e definição", "Carbono 3K, 12K ou 18K alinhado ao estilo", "EVA Soft firme ou Medium"],
            ],
        },
        "secoes": [
            ("Por que copiar a raquete do amigo quase sempre dá errado", [
                "O erro mais comum nas quadras de Beach Tennis é escolher a raquete pela marca do momento, pelo visual ou porque o parceiro de jogo gostou. Duas pessoas da mesma categoria podem ter biotipos, velocidades de braço, frequências semanais e históricos articulares completamente diferentes.",
                "Uma raquete excelente na mão de quem joga com swing curto e forte pode parecer 'dura demais' ou 'sem controle' para quem ainda está ajustando o tempo de bola. Em vez de procurar um modelo famoso, o caminho seguro é começar pelo seu perfil real de jogo.",
            ]),
            ("Os 4 pilares técnicos que realmente definem uma raquete", [
                "<b>1. Peso:</b> a maioria das raquetes de Beach Tennis varia entre 315g e 345g. Modelos mais leves oferecem manuseio mais ágil na rede; modelos um pouco mais pesados trazem estabilidade contra bolas fortes, desde que o braço suporte o esforço ao longo de 2 ou 3 sets.",
                "<b>2. Balance (ponto de equilíbrio):</b> medido em centímetros a partir da base do cabo. Balance mais baixo (próximo ao cabo) facilita defesa e manobrabilidade; balance mais alto (cabeça mais pesada) ajuda a gerar alavanca no smash e no saque, mas exige mais do cotovelo e do ombro.",
                "<b>3. Núcleo (EVA):</b> o EVA mais macio (Soft / Extra Soft) absorve melhor a vibração e ajuda a bola a sair com menos esforço; o EVA mais firme entrega resposta mais direta e precisa em golpes rápidos, exigindo técnica mais limpa.",
                "<b>4. Material da face e furação:</b> fibra de vidro tende a ser mais elástica e confortável; carbono 3K, 12K e 18K mudam a sensação de rigidez junto com o molde, a espessura (geralmente 20mm a 22mm) e o padrão de furos.",
            ]),
            ("Como o seu ritmo semanal muda a escolha", [
                "Quem joga 1 vez por semana por lazer precisa de conforto imediato e perdão nos golpes fora do centro. Já quem treina 3x, 4x ou mais por semana — ou disputa torneios com vários jogos no mesmo dia — sofre muito mais com fadiga acumulada se o conjunto peso + balance + rigidez estiver fora do ideal.",
                "Na dúvida antes de investir em uma raquete nova, vale mapear primeiro sua categoria, frequência, objetivos e se existe algum incômodo no braço.",
            ]),
        ],
        "faq": [
            ("Qual o peso ideal de uma raquete de Beach Tennis?", "Em geral entre 315g e 345g, mas o peso isolado engana: uma raquete de 325g com balance alto pode parecer muito mais pesada na mão do que uma de 335g com balance baixo."),
            ("Raquete mais cara sempre é melhor?", "Não. Modelos topo de linha costumam ser mais rígidos e exigentes tecnicamente. Para quem busca conforto ou ainda está evoluindo de categoria, uma raquete muito rígida pode atrapalhar o controle e aumentar a vibração no braço."),
            ("A Vanessa Kreitchmann vende raquetes?", "Não. A Vanessa atua de forma independente em consultorias individuais por videochamada, analisando o perfil de cada atleta para orientar especificações e modelos compatíveis sem vínculo com venda de equipamento."),
        ],
        "relacionados": ["carbono-3k-12k-18k-beach-tennis", "peso-e-balance-raquete-beach-tennis", "primeira-raquete-beach-tennis-iniciantes"],
    },
    {
        "slug": "raquete-beach-tennis-dor-no-cotovelo-epicondilite",
        "tag": "Conforto e prevenção",
        "tempo": "5 min de leitura",
        "title": "Dor no cotovelo (epicondilite) no Beach Tennis: como a raquete influencia",
        "meta_title": "Dor no cotovelo no Beach Tennis (Epicondilite): o papel da raquete | Vanessa Kreitchmann",
        "desc": "Entenda como peso, balance alto, rigidez e vibração da raquete afetam cotovelo, ombro e punho no Beach Tennis — e o que observar antes de comprar.",
        "resumo": "Desconforto no cotovelo (como a epicondilite lateral), ombro ou punho no Beach Tennis costuma envolver três fatores: técnica, volume de jogos e equipamento inadequado. Na raquete, os principais vilões para o braço são excesso de rigidez, balance muito alto (cabeça pesada), peso acima do que o atleta sustenta e absorção de vibração insuficiente.",
        "aviso_medico": "Consultoria técnica de equipamento. Este conteúdo é educativo e não substitui avaliação médica ou fisioterapêutica. Em caso de dor persistente, procure um profissional de saúde.",
        "tabela": {
            "cols": ["Característica da raquete", "O que tende a sobrecarregar o braço", "O que tende a trazer mais conforto"],
            "rows": [
                ["Balance (equilíbrio)", "Cabeça muito pesada (balance alto)", "Balance médio a baixo, mais próximo da mão"],
                ["Núcleo (EVA)", "EVA muito rígido com retorno seco", "EVA Soft com boa absorção de impacto"],
                ["Peso", "Pesada demais para o ritmo de jogos", "Peso ajustado à força e duração das partidas"],
                ["Empunhadura (grip)", "Cabo fino demais (força o aperto)", "Espessura de overgrip adequada ao tamanho da mão"],
            ],
        },
        "secoes": [
            ("Por que a dor no cotovelo aparece mesmo em quem já joga bem", [
                "Um mito frequente é achar que desconforto no cotovelo só acontece com iniciantes. Na prática das consultorias, atletas das categorias D, C e B que jogam 3x ou mais por semana aparecem com muita frequência relatando incômodo no cotovelo, ombro ou punho.",
                "Quando você aumenta a frequência semanal ou joga torneios com várias partidas seguidas, pequenas vibrações repetitivas e uma cabeça de raquete pesada demais passam a cobrar a conta na musculatura do antebraço.",
            ]),
            ("O que olhar na raquete se você sente desconforto após jogar", [
                "<b>Balance alto disfarçado:</b> muita gente compra uma raquete achando leve na balança (ex.: 325g), mas com peso concentrado na ponta. A alavanca sobre o cotovelo no bloqueio e no smash aumenta bastante.",
                "<b>Rigidez do conjunto:</b> não é só o número do carbono (3K, 12K, 18K) que define a dureza — o formato do molde, a espessura, a resina e o EVA trabalham juntos. Um conjunto seco transfere o choque direto para a articulação.",
                "<b>Bola batida fora do centro (ponto doce pequeno):</b> raquetes exigentes com ponto doce reduzido torcem mais na mão quando a bola não pega limpa, multiplicando a vibração no punho e no cotovelo.",
                "<b>Cabo fino demais:</b> segurar um cabo fino obriga você a apertar demais os dedos o jogo inteiro, tensionando justamente os tendões ligados ao cotovelo.",
            ]),
            ("Ajuste de equipamento + cuidado físico caminham juntos", [
                "Trocar para uma raquete adequada ao seu braço reduz muito a sobrecarga mecânica em quadra, mas não dispensa acompanhamento médico ou fisioterapêutico quando a dor já está instalada. O ideal é alinhar o equipamento ao seu momento atual antes de voltar a forçar treinos pesados.",
            ]),
        ],
        "faq": [
            ("Raquete mais leve sempre resolve dor no cotovelo?", "Nem sempre. Se a raquete for leve demais e muito rígida ou com balance alto, ela pode vibrar ainda mais ao rebater bolas pesadas. O segredo está no equilíbrio entre peso, balance e absorção do EVA."),
            ("Qual carbono machuca menos o braço?", "Não existe uma regra fixa só pelo número do carbono. A sensação real de maciez depende da combinação entre o tecido da face, o molde e a densidade do EVA."),
            ("Trocar o overgrip ajuda?", "Ajustar a espessura do cabo para que a mão feche com firmeza natural — sem precisar esmagar o grip — costuma aliviar bastante a tensão no antebraço."),
        ],
        "relacionados": ["peso-e-balance-raquete-beach-tennis", "carbono-3k-12k-18k-beach-tennis", "quando-trocar-raquete-beach-tennis"],
    },
    {
        "slug": "carbono-3k-12k-18k-beach-tennis",
        "tag": "Materiais e tecnologia",
        "tempo": "5 min de leitura",
        "title": "Carbono 3K, 12K ou 18K no Beach Tennis: qual a diferença na prática?",
        "meta_title": "Carbono 3K, 12K ou 18K no Beach Tennis: qual escolher? | Vanessa Kreitchmann",
        "desc": "Entenda de forma simples a diferença real entre carbono 3K, 12K, 18K e fibra de vidro nas raquetes de Beach Tennis e por que o número sozinho não basta.",
        "resumo": "O número no carbono (3K, 12K, 18K) indica quantos mil filamentos existem em cada feixe da trama do tecido (3 mil, 12 mil ou 18 mil). Ele NÃO significa 'nível de qualidade' nem garante sozinho se a raquete é dura ou macia: na prática, o comportamento em quadra depende da soma entre a face, o EVA interno, a espessura e o molde.",
        "tabela": {
            "cols": ["Material da face", "O que significa", "Sensação mais comum em quadra", "Ponto de atenção"],
            "rows": [
                ["Fibra de vidro", "Fibras de vidro trançadas", "Mais elástica, macia e fácil de soltar a bola", "Menor precisão em bolas muito rápidas"],
                ["Carbono 3K", "3.000 filamentos por feixe", "Resposta equilibrada, ótimo toque e controle", "Varia bastante conforme o EVA usado"],
                ["Carbono 12K", "12.000 filamentos por feixe", "Toque firme e estável em trocas rápidas", "Pode exigir mais do braço em moldes rígidos"],
                ["Carbono 18K", "18.000 filamentos por feixe", "Trama densa, sensação bem responsiva", "Pode ser macia ou firme dependendo do EVA e da resina"],
            ],
        },
        "secoes": [
            ("O maior mito da quadra: achar que 18K é sempre 'melhor' que 3K", [
                "Muita gente trata 3K, 12K e 18K como se fossem versões 'básica, intermediária e profissional'. Isso não é verdade. Existem atletas profissionais jogando com carbono 3K, assim como existem raquetes 18K super confortáveis e raquetes 3K bem firmes.",
                "O número 'K' apenas descreve a quantidade de filamentos em cada fita entrelaçada na face da raquete. A rigidez final que você sente na batida depende também da quantidade de camadas, da resina usada na fábrica, da espessura da estrutura e, principalmente, do EVA interno.",
            ]),
            ("Como sentir a diferença entre face e EVA na prática", [
                "<b>Toque mais macio e maior tempo de contato:</b> ajuda quem busca controle, facilidade no lob e absorção de impacto. Em geral aparece quando a face trabalha junto de um EVA Soft bem calibrado.",
                "<b>Toque mais seco e resposta rápida:</b> favorece quem já domina o tempo de bola, gosta de acelerar o jogo na rede e prefere sentir a bola sair imediatamente da face sem efeito 'trampolim'.",
            ]),
            ("Por que testar só pelo nome do carbono leva a compras erradas", [
                "Duas raquetes com 'Carbono 12K' escrito na face podem jogar de maneiras opostas se uma tiver 20mm com balance baixo e EVA Extra Soft, e a outra tiver 22mm com balance alto e EVA Medium.",
                "Por isso, na hora de escolher, olhe sempre o conjunto completo — não apenas o selo do carbono estampado na pintura.",
            ]),
        ],
        "faq": [
            ("Carbono 18K é sempre mais duro que 3K?", "Não necessariamente. Dependendo do tipo de trama, da resina e do EVA interno, uma raquete 18K pode ter sensação mais elástica e confortável do que uma 3K construída com EVA mais firme."),
            ("Iniciante pode usar raquete de carbono?", "Pode sim, desde que o conjunto (especialmente EVA, peso e balance) seja amigável e confortável. O problema não é usar carbono, e sim escolher um modelo rígido e exigente demais para quem está começando."),
            ("Qual a diferença entre fibra de vidro e carbono?", "A fibra de vidro costuma ser mais flexível, confortável e acessível, ajudando a bola a sair com facilidade; o carbono entrega maior estabilidade estrutural, durabilidade de resposta e controle em golpes mais rápidos."),
        ],
        "relacionados": ["como-escolher-raquete-beach-tennis", "peso-e-balance-raquete-beach-tennis", "raquete-beach-tennis-dor-no-cotovelo-epicondilite"],
    },
    {
        "slug": "primeira-raquete-beach-tennis-iniciantes",
        "tag": "Iniciantes",
        "tempo": "5 min de leitura",
        "title": "Primeira raquete de Beach Tennis: como escolher sem gastar duas vezes",
        "meta_title": "Primeira raquete de Beach Tennis para iniciantes: guia prático | Vanessa Kreitchmann",
        "desc": "Vai comprar sua primeira raquete de Beach Tennis? Veja o que priorizar para evoluir mais rápido, proteger o braço e evitar trocar em 2 meses.",
        "resumo": "Quem compra a primeira raquete de Beach Tennis costuma cair em um de dois extremos: pegar uma raquete muito básica que trava a evolução em poucas semanas, ou investir direto em um modelo avançado e rígido difícil de controlar. A melhor primeira raquete combina conforto, peso moderado, ponto doce amplo e margem para acompanhar sua evolução para a categoria D.",
        "tabela": {
            "cols": ["Erro comum na 1ª compra", "O que acontece na quadra", "O que fazer no lugar"],
            "rows": [
                ["Comprar a mais barata sem critério", "Vibra demais e você troca em poucos meses", "Buscar um conjunto confortável que acompanhe sua evolução"],
                ["Copiar a raquete do professor ou atleta A/B", "Bola escapa fácil e o braço cansa rápido", "Priorizar controle, ponto doce amplo e EVA Soft"],
                ["Escolher só pela cor ou marca famosa", "Peso ou balance fora do seu biotipo", "Analisar peso, balance e frequência semanal antes"],
            ],
        },
        "secoes": [
            ("Por que a primeira raquete faz tanta diferença na evolução", [
                "Nos primeiros 6 meses de Beach Tennis, seu corpo ainda está aprendendo o tempo de bola, o posicionamento na rede e a mecânica do saque. Uma raquete que exige batida perfeita o tempo todo gera frustração — parece que você não está evoluindo, quando na verdade o equipamento não está perdoando erros normais de aprendizagem.",
                "Por outro lado, acertar na primeira raquete faz os golpes encaixarem mais rápido, protege seu braço desde o início e evita o clássico gasto em dobro de comprar errado e precisar vender pouco tempo depois.",
            ]),
            ("Checklist prático para escolher sua primeira raquete", [
                "<b>1. Conforto e ponto doce generoso:</b> procure um conjunto que facilite colocar a bola em quadra mesmo quando o contato não sai exatamente no meio da raquete.",
                "<b>2. Peso e balance equilibrados:</b> evite extremos (nem pesada demais na cabeça, nem leve demais a ponto de perder estabilidade).",
                "<b>3. Pense nos próximos 12 meses:</b> se você já está pegando gosto e pretende jogar 2x ou 3x por semana com aulas, vale escolher um modelo que sirva bem hoje e continue rendendo quando você subir para a categoria D.",
            ]),
        ],
        "faq": [
            ("Quanto tempo dura a primeira raquete antes de precisar trocar?", "Quando escolhida corretamente para o seu ritmo de aulas e jogos, uma boa primeira raquete acompanha tranquilamente toda a fase iniciante e a transição para a categoria D."),
            ("Vale a pena fazer consultoria sendo iniciante?", "Sim — é justamente a fase em que mais gente gasta duas vezes por comprar por impulso. Uma orientação técnica inicial evita investir em um modelo que você vai encostar em poucos meses."),
            ("Preciso comprar uma raquete profissional logo de início?", "Não. Modelos muito rígidos voltados a atletas avançados costumam dificultar o controle e aumentar o risco de desconforto no braço de quem está começando."),
        ],
        "relacionados": ["como-escolher-raquete-beach-tennis", "peso-e-balance-raquete-beach-tennis", "quando-trocar-raquete-beach-tennis"],
    },
    {
        "slug": "peso-e-balance-raquete-beach-tennis",
        "tag": "Especificações técnicas",
        "tempo": "5 min de leitura",
        "title": "Peso e balance da raquete de Beach Tennis: controle vs potência",
        "meta_title": "Peso e balance na raquete de Beach Tennis: guia técnico | Vanessa Kreitchmann",
        "desc": "Descubra como o peso (em gramas) e o balance (em cm) mudam completamente a manobrabilidade, a potência e o conforto da sua raquete de Beach Tennis.",
        "resumo": "O peso diz quantos gramas a raquete tem na balança; o balance (ponto de equilíbrio, medido em cm a partir da ponta do cabo) diz onde esse peso está distribuído. Balance mais baixo dá agilidade e controle na rede; balance mais alto aumenta a potência no smash e no saque, mas exige mais do braço.",
        "tabela": {
            "cols": ["Tipo de balance", "Sensação na mão", "Onde ajuda mais", "Cuidado principal"],
            "rows": [
                ["Baixo (mais perto do cabo)", "Parece mais leve e ágil", "Defesa, voleio rápido e troca curta na rede", "Pode exigir mais braço para gerar potência no fundo"],
                ["Médio (equilibrado)", "Versátil e previsível", "Jogadores que alternam defesa e ataque", "Precisa casar bem com o peso total e EVA"],
                ["Alto (mais peso na cabeça)", "Parece mais pesada na ponta", "Saque potente e smash agressivo", "Aumenta a alavanca sobre cotovelo e ombro"],
            ],
        },
        "secoes": [
            ("Por que duas raquetes de 330g parecem ter pesos diferentes", [
                "Se você segurar um cabo de vassoura pelo meio e depois pela ponta, o peso na balança é exatamente o mesmo — mas a força que o seu punho faz muda drasticamente. Na raquete de Beach Tennis acontece exatamente a mesma coisa.",
                "Uma raquete de 330g com balance baixo (peso concentrado perto da mão) parece super leve e rápida nas trocas de rede. Já uma raquete de 325g com balance alto (peso lá em cima, na cabeça) cansa muito mais o braço no final de um dia de jogos.",
            ]),
            ("Como saber se o seu balance atual está te travando", [
                "<b>Sinais de balance alto demais para você:</b> atraso frequente nas bolas rápidas na rede, sensação de braço pesado após 1 hora de jogo ou incômodo no cotovelo/ombro.",
                "<b>Sinais de falta de massa ou balance baixo demais:</b> sensação de que a raquete 'gira na mão' quando você defende um smash forte, ou necessidade de fazer força exagerada para a bola chegar ao fundo da quadra.",
                "<b>Atenção ao overgrip e protetores:</b> adicionar overgrips extras no cabo puxa o balance para baixo (e soma peso); colocar fita protetora no topo da cabeça puxa o balance para cima.",
            ]),
        ],
        "faq": [
            ("Como medir o balance da minha raquete em casa?", "Equilibre a raquete na horizontal sobre o dedo ou a quina de uma mesa até ela ficar parada sem tombar; depois meça com uma régua a distância da ponta inferior do cabo até esse ponto de equilíbrio."),
            ("Colocar silicone ou peso extra resolve qualquer raquete?", "Pequenos ajustes podem refinar uma raquete que já é próxima do seu perfil, mas não transformam uma estrutura rígida demais ou totalmente incompatível na raquete ideal."),
            ("Qual balance é melhor para quem joga na esquerda ou na direita?", "Mais do que o lado da quadra, o balance ideal depende do seu estilo (mais definidor ou construtor), força física, velocidade de reação na rede e histórico de conforto no braço."),
        ],
        "relacionados": ["como-escolher-raquete-beach-tennis", "raquete-beach-tennis-dor-no-cotovelo-epicondilite", "quando-trocar-raquete-beach-tennis"],
    },
    {
        "slug": "quando-trocar-raquete-beach-tennis",
        "tag": "Decisão de compra",
        "tempo": "5 min de leitura",
        "title": "Quando trocar de raquete de Beach Tennis (e quando é só ajuste)",
        "meta_title": "Quando trocar de raquete de Beach Tennis? 5 sinais claros | Vanessa Kreitchmann",
        "desc": "Saiba identificar quando sua raquete de Beach Tennis já passou do ponto ou não acompanha mais sua categoria — e quando basta um ajuste simples.",
        "resumo": "Nem toda fase ruim em quadra se resolve comprando raquete nova. Vale trocar quando há desgaste estrutural real (perda de resposta do EVA, trincas), quando você evoluiu de categoria e a raquete limitou seu jogo, ou quando o equipamento atual está causando desconforto recorrente no braço. Antes de trocar, vale checar grip, tratamento e adaptação.",
        "tabela": {
            "cols": ["Situação em quadra", "Sinal de troca de raquete?", "O que verificar primeiro"],
            "rows": [
                ["Bola 'morre' na face ou som mudou", "Sim (possível fadiga de EVA ou trinca)", "Inspecionar moldura, furos e tempo de uso intenso"],
                ["Subiu de categoria e falta estabilidade", "Provavelmente sim", "Comparar rigidez, peso e balance com seu nível atual"],
                ["Dor recorrente no cotovelo/ombro", "Avaliar troca + avaliação médica", "Checar balance, rigidez e espessura do grip"],
                ["Bola escorrega no efeito", "Nem sempre", "Verificar desgaste do tratamento (areia/grip de face)"],
            ],
        },
        "secoes": [
            ("5 sinais reais de que chegou a hora de trocar de raquete", [
                "<b>1. Você evoluiu de categoria:</b> a raquete que era perfeita quando você começou pode ficar instável contra bolas mais rápidas quando você chega nas categorias C ou B.",
                "<b>2. Fadiga do material:</b> quem joga 3x a 5x por semana, expõe a raquete a sol forte ou guarda no porta-malas quente percebe o EVA perdendo elasticidade e a resposta ficando irregular.",
                "<b>3. Sinais físicos de trinca na estrutura ou entre furos:</b> mesmo rachaduras pequenas alteram a vibração e comprometem o conforto e o desempenho.",
                "<b>4. Você precisa forçar demais todos os golpes:</b> se toda bola exige esforço máximo para andar ou, ao contrário, qualquer toque escapa sem controle mesmo após semanas de adaptação.",
                "<b>5. Desconforto constante no braço:</b> quando peso, balance ou rigidez não combinam com o seu físico e o incômodo se repete após os jogos.",
            ]),
            ("Quando NÃO precisa comprar outra raquete ainda", [
                "<b>Troca de overgrip:</b> um grip gasto ou fino demais faz a raquete escorregar e muda completamente a sensação do golpe.",
                "<b>Tempo de adaptação:</b> se você comprou a raquete há menos de 2 semanas e jogou só 2 ou 3 vezes, seu braço ainda está ajustando o tempo de bola.",
                "<b>Tratamento da face:</b> quando o único incômodo é a falta de aderência para spin e a estrutura está intacta, renovar o tratamento resolve sem trocar o equipamento inteiro.",
            ]),
        ],
        "faq": [
            ("Quanto tempo dura uma raquete de Beach Tennis?", "Depende muito da frequência semanal e dos cuidados (especialmente evitar calor excessivo em porta-malas e batidas na areia/poste). Jogadores recreativos usam por mais de 1 a 2 anos; quem treina todos os dias e disputa torneios sente a perda de resposta mais cedo."),
            ("Se minha raquete atual está boa, a consultoria diz isso?", "Sim. Como a Vanessa não vende raquetes, o foco é técnico e honesto: se o seu caso for ajuste ou se valer manter o modelo atual, você recebe essa orientação clara."),
            ("Como descobrir qual raquete escolher na troca?", "O ideal é analisar o que você gosta e o que te incomoda na raquete atual junto da sua categoria, frequência semanal e eventuais dores — em vez de trocar no escuro."),
        ],
        "relacionados": ["como-escolher-raquete-beach-tennis", "raquete-beach-tennis-dor-no-cotovelo-epicondilite", "peso-e-balance-raquete-beach-tennis"],
    },
]
