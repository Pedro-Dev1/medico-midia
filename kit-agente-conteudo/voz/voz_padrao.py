# VOZ PADRÃO DOS VÍDEOS DA MEDICO (escolhida pelo usuário em 12/12/2026): ElevenLabs "Liam", modelo eleven_v3, em português.
# Amostra aprovada: videos/gravacao-tela/v2-voz/alternativa-liam-masculina.mp3
# Uso em um narrar.py:  sys.path.insert(0,'/mnt/project-files/medico-instagram/voz-padrao'); from voz_padrao import falar
#                        falar('Na Médicô você agenda sem ligar.', 'audio/fala1.mp3')   # na fala escrever "Médicô"
# Linha de comando:      python3 voz_padrao.py saida.mp3 "texto"
# A chave xi-api-key é injetada pelo proxy em api.elevenlabs.io; nunca gravar chave em arquivo.
# Plano grátis: 10 mil caracteres por mês; o eleven_v3 gasta 1 crédito por caractere.
import json,os,sys,urllib.request
VOZ_ID='TX3LPaxmHKxFdv7VOQHJ'   # Liam (voz pronta da ElevenLabs, funciona no plano grátis pela API)
MODELO='eleven_v3'
CFG={'stability':0.5}            # eleven_v3 aceita só 0.0 (criativo), 0.5 (natural) ou 1.0 (robusto)
def falar(texto,saida,cfg=None):
    if os.path.exists(saida) and os.path.getsize(saida)>0: return saida
    body={'text':texto,'model_id':MODELO,'language_code':'pt','voice_settings':{**CFG,**(cfg or {})}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOZ_ID}?output_format=mp3_44100_128',
        data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    os.makedirs(os.path.dirname(os.path.abspath(saida)),exist_ok=True)
    open(saida,'wb').write(urllib.request.urlopen(r,timeout=300).read());return saida
if __name__=='__main__': print(falar(sys.argv[2],sys.argv[1]))
