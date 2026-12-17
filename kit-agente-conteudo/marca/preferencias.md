# Preferências aprendidas com o dono (até 17/12/2026)

## Visual
- Padrão aprovado: fundo vermelho cheio (#F83E3E, gradiente radial #F4231B → #E3140E → #C90E0A), título branco grande, cards brancos. Referência: modelos/feed-carrossel/carrossel.html.
- O "visual novo" (fundos claros alternados) foi rejeitado em 30/11/2026: não usar.
- Logo marca d'água sempre no canto superior direito: branco, 150 px, 60% de opacidade. Feed 100 px do topo/direita; Stories/Reels 270 px do topo, 100 px da direita (classe .wm em base.css).
- Feed e carrossel 1080×1350; Stories e Reels 1080×1920. Nada cortado nas bordas. Texto de Story fora dos 250 px do topo e da base.
- Rejeitados: personagens ilustrados em SVG, olho desenhado em SVG, fotos de banco de imagem, rótulos "Eu marcando…"/"Jeito atual/novo".
- Preferidos: posts chamativos (balões de conversa "Quem nunca?", notificações de celular, "Convencional x Na MediCo"), telas reais do site no celular.

## Conteúdo
- Conteúdo educativo de saúde para salvar e compartilhar; o produto entra no fechamento, não como assunto principal. Posts focados só em recurso do produto foram rejeitados.
- Nunca: teleconsulta/vídeo (não existe), "baixe o app" (é site), "R$ 0" de um jeito que pareça consulta grátis (só o cadastro é grátis), código de 6 dígitos em vídeo, marcas de remédio, promessa de emagrecimento, imitar polícia/órgão oficial, risada "kkkk" no gancho.
- Legenda: gancho na 1ª linha, corpo curto, emojis moderados, CTA ("Salva pra depois", "Link na bio"), 5 a 8 hashtags.
- Story: não fazer arte separada; o dono reposta o post do feed pelo app.
- Marcar profissionais parceiros com user_tags e menção na legenda quando autorizado.

## Vídeo (Reels/TikTok)
- Voz padrão: ElevenLabs "Liam" (TX3LPaxmHKxFdv7VOQHJ), modelo eleven_v3, language_code pt, stability 0.5. Na fala escrever "Médicô"; na tela "MediCo".
- Gancho de curiosidade no 1º segundo, sem splash no começo. Música lo-fi a -34 dB (audio/musica-A-lofi.mp3). TikTok: sem música (o dono põe no app).
- O dono exige 4K (2160×3840). Exportar: libx264 high, nível 4.2 (5.1 em 4K), 30 fps, GOP 60, ~9 a 18 Mbps, AAC 256k 48 kHz. Com bitrate baixo o Instagram borra.
- Gerar também uma prévia leve 720p (arquivos >70 MB não abrem no celular do dono).
