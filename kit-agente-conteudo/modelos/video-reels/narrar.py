# Gera a narração na ElevenLabs, grava os tempos das falas no video.html, renderiza e junta tudo.
# Uso: python3 narrar.py   (a chave xi-api-key é injetada pelo proxy; nunca gravar em arquivo)
# K4=1 renderiza em 4K (2160x3840). RENDER=0 só refaz o áudio sobre o vídeo mudo já renderizado.
# Sem splash no começo: o gancho precisa aparecer no primeiro segundo.
import hashlib,json,os,re,shutil,subprocess,urllib.request
T=os.path.dirname(os.path.abspath(__file__));D=T+'/..'
K4=os.environ.get('K4')=='1'
MUS=os.environ.get('MUS','/mnt/project-files/medico-instagram/videos/paciente/opcoes-som/musica-A-lofi.mp3')
VOZ='nPczCjzI2devNBz1zQrb';VEL=0.945  # Brian, voz aprovada
H={'Content-Type':'application/json'}
def req(path,body):
    r=urllib.request.Request('https://api.elevenlabs.io'+path,data=json.dumps(body).encode(),headers=H)
    return urllib.request.urlopen(r).read()
# (cena, fala, estilo); "Médicô" só na fala, na tela é "MediCo"
FALAS=[(0,'Tá usando caneta pra emagrecer sem receita?',.35),
(1,'Para tudo. Isso pode sair caro pra sua saúde.',.3),
(2,'Esse remédio precisa de avaliação: a dose certa, exames e acompanhamento.',.2),
(2,'Sem isso, os efeitos colaterais podem ser sérios.',.25),
(3,'Não sabe quem pode te receitar?',.25),
(3,'Ou acha que não tem tempo pra consulta?',.25),
(4,'Chama a Médicô. Você encontra endocrinologista e nutricionista perto de você, vê só os horários livres e agenda sem telefonar.',.2),
(5,'Não se arrisque por falta de tempo. Agende agora sua consulta com um especialista. Link na bio.',.3)]
os.makedirs(D+'/audio',exist_ok=True);durs=[]
for i,(_,txt,st) in enumerate(FALAS):
    cfg={'text':txt,'model_id':'eleven_multilingual_v2','voice_settings':{'stability':.45 if st>.2 else .5,'similarity_boost':.75,'style':st,'speed':VEL}}
    f=f"{D}/audio/fala{i+1}-{hashlib.md5((VOZ+json.dumps(cfg)).encode()).hexdigest()[:8]}.mp3"
    if not os.path.exists(f): open(f,'wb').write(req(f'/v1/text-to-speech/{VOZ}?output_format=mp3_44100_128',cfg))
    durs.append((f,float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))))
# início de cada fala: logo depois da anterior; troca de cena ganha folga pra animação de entrada
ts=[];t=.15
for i,((sc,*_),(_,d)) in enumerate(zip(FALAS,durs)):
    if i and sc!=FALAS[i-1][0]: t+=.6
    ts.append(round(t,2));t+=d+.3
END=round(t+1.4,2)
TL={'t':ts,'s':[s for s,*_ in FALAS],'end':END}
h=open(T+'/video.html').read()
h=re.sub(r'const TL=\{.*?\};',f'const TL={json.dumps(TL)};',h)
open(T+'/video.html','w').write(h)
for i,(f,d) in enumerate(durs): print(f'fala{i+1}: {ts[i]:.2f}s +{d:.2f}s')
print('vídeo final',END,'s')
if os.environ.get('SO_TEMPOS')=='1': raise SystemExit
fr=os.environ.get('FRAMES','/tmp/caneta-sem-receita-frames');R='2160x3840' if K4 else '1080x1920'
mudo=D+f'/caneta-sem-receita-mudo-{R}.mp4'
if os.environ.get('RENDER','1')=='1':
    if not os.environ.get('RESUME'): shutil.rmtree(fr,ignore_errors=True)
    subprocess.check_call(['node',T+'/render.js',fr],env={**os.environ,'SCALE':'2' if K4 else '1','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',fr+'/f%05d.jpg',
     '-c:v','libx264','-profile:v','high','-crf','16','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',mudo])
ins=[];flt=[]
for i,(f,d) in enumerate(durs):
    ms=int(ts[i]*1000);ins+=['-i',f];flt.append(f'[{i+1}:a]adelay={ms}|{ms}[a{i}]')
ins+=['-stream_loop','-1','-i',MUS];n=len(FALAS)
flt.append(f'[{n+1}:a]atrim=0:{END},volume={os.environ.get("GANHO","-34")}dB,afade=t=in:d=0.5,afade=t=out:st={END-2}:d=2[m]')
mix=''.join(f'[a{i}]' for i in range(n))+f'[m]amix=inputs={n+1}:normalize=0,apad,atrim=0:{END}[a]'
OUT=D+f'/caneta-sem-receita-{R}.mp4'
# taxa alta: com ~2 Mbps o Instagram reduz pra 720p borrado
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',mudo,*ins,'-filter_complex',';'.join(flt)+';'+mix,'-map','0:v','-map','[a]',
 '-c:v','libx264','-profile:v','high',*(['-level','5.1','-b:v','40M','-maxrate','45M','-bufsize','80M'] if K4 else ['-level','4.2','-b:v','12M','-maxrate','15M','-bufsize','24M']),'-g','60','-r','30','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',OUT])
print('ok',OUT)
