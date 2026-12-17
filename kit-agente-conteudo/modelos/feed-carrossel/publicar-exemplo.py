# uso: python3 publicar.py <1|2|3>
# 1 = seg 14/12 imagem única "Dor há 3 dias"; 2 = qua 16/12 carrossel insolação (6); 3 = sex 18/12 carrossel farmacinha de viagem (7).
# Story: usuário reposta pelo app. Legenda: caption-N.txt (texto puro).
import sys,json,time,urllib.request,urllib.parse,os
n=sys.argv[1];B='https://raw.githubusercontent.com/Pedro-Dev1/medico-midia/claude/project-thread-tgtyoh/feed/semana-dez-4/'
API='https://graph.instagram.com/v21.0/'
DIR={'1':'seg-14-12-dor-3-dias','2':'qua-16-12-insolacao','3':'sex-18-12-farmacinha-viagem'}[n]
NS={'1':0,'2':6,'3':7}[n]
def post(path,data):
    req=urllib.request.Request(API+path,data=urllib.parse.urlencode(data).encode(),method='POST')
    try: return json.load(urllib.request.urlopen(req,timeout=90))
    except urllib.error.HTTPError as e: print(e.read().decode()); raise
def wait(i):
    for _ in range(20):
        time.sleep(4)
        try:
            if json.load(urllib.request.urlopen(f"{API}{i}?fields=status_code",timeout=30)).get('status_code')=='FINISHED': return
        except Exception as e: print(e)
cap=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'caption-{n}.txt')).read().strip()
if NS:
    kids=[]
    for k in range(1,NS+1):
        c=post('me/media',{'image_url':B+f'{DIR}/slide-{k}.jpg','is_carousel_item':'true'});wait(c['id']);kids.append(c['id']);print('slide',k,c['id'])
    c=post('me/media',{'media_type':'CAROUSEL','children':','.join(kids),'caption':cap})
else:
    c=post('me/media',{'image_url':B+f'{DIR}/post-dor-3-dias.jpg','caption':cap})
wait(c['id'])
r=post('me/media_publish',{'creation_id':c['id']})
print('LINK',json.load(urllib.request.urlopen(f"{API}{r['id']}?fields=permalink",timeout=30)).get('permalink'))
