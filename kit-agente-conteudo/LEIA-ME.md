# Kit do agente de conteúdo da MediCo

Arquivos de marca, modelos e scripts que o agente de conteúdo (posts, carrosséis, Reels, voz) usa hoje. Sem segredos: tokens ficam só nas variáveis de ambiente da aplicação.

- marca/: fatos do produto (usar só estes), guia de marca e preferências aprendidas.
- modelos/feed-carrossel/: carrossel padrão vermelho (carrossel.html#N renderiza o slide N) + render Playwright + exemplo de publicação pela Graph API.
- modelos/capa-reels/: capa padrão de Reels (`node render-capa.js saida.png "tag" "título" "sub"`).
- modelos/video-reels/: animação HTML quadro a quadro + narrar.py (voz, tempos, render, mixagem com ffmpeg).
- voz/voz_padrao.py: narração ElevenLabs com a voz padrão (Liam, eleven_v3).
- audio/musica-A-lofi.mp3: trilha aprovada.
