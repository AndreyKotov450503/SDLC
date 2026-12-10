"""Draw original engineering diagrams from project data (no source image editing)."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
P=Path(__file__).resolve().parent
font='/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf'
if not Path(font).exists():font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def f(n):return ImageFont.truetype(font,n)
def box(d,xy,text,fill='#e8f2ff',stroke='#27547d',size=24):
 d.rounded_rectangle(xy,22,fill=fill,outline=stroke,width=3)
 a,b,c,e=xy;d.multiline_text(((a+c)/2,(b+e)/2),text,font=f(size),fill=stroke,anchor='mm',align='center',spacing=10)
def arrow(d,a,b):
 d.line([a,b],fill='#365f81',width=5);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-20*math.cos(ang-.45),b[1]-20*math.sin(ang-.45)),(b[0]-20*math.cos(ang+.45),b[1]-20*math.sin(ang+.45))],fill='#365f81')
im=Image.new('RGB',(1600,930),'white');d=ImageDraw.Draw(im)
d.text((45,30),'Веб-архитектура системы тренировок',font=f(42),fill='#19385f')
box(d,(55,155,460,340),'Браузер · Веб-интерфейс\nЖурнал · План · Цели\nГрафик прогресса')
box(d,(570,110,1010,250),'HTTPS · REST API\nЗапросы и ответы JSON',fill='#f2f2f2')
box(d,(520,355,1080,685),'Сервер · Модульный монолит\nCatalog · Journal · Planner\nAnalytics · Goals\nRepository · BackupService',fill='#e8f5e9',stroke='#297431',size=26)
box(d,(1160,365,1545,575),'База данных\nУпражнения, результаты,\nплан и цели',fill='#fff3e0',stroke='#a75108',size=23)
box(d,(1160,690,1545,830),'CSV-экспорт\nРезервные копии\nПроверка восстановления',fill='#f3e5f5',stroke='#7021a3',size=23)
arrow(d,(460,200),(570,180));arrow(d,(790,250),(790,355));arrow(d,(1080,470),(1160,470));arrow(d,(1080,640),(1160,730))
d.multiline_text((65,420),'HTTP-запросы по HTTPS\nHTML · CSS · JavaScript',font=f(25),fill='#365f81',spacing=16)
d.text((45,870),'Веб-клиент → серверные сценарии → база данных · CSV и резервные копии на сервере',font=f(23),fill='#333333')
im.save(P/'architecture.png')
im=Image.new('RGB',(1700,900),'white');d=ImageDraw.Draw(im)
d.text((45,30),'План системы тренировок: 3 итерации по 2 недели',font=f(40),fill='#19385f')
xs=[300,750,1200]
headers=['Итерация 1\n09–20.11.2026','Итерация 2\n23.11–04.12.2026','Итерация 3\n07–18.12.2026']
sen=['JSON, каталог, ввод\nОбщие работы\n56 ч','История, план\nРасчет точек графика\n56 ч','График, цели, копии\nИнтеграция и review\n72 ч']
jun=['—','—','CSV, интерфейс целей\nПриемка и пакеты\n32 ч']
res=['M1: сохранение\nи перезапуск','M2: план и история\nТочки графика','M3: релиз 1.0\nCSV и восстановление']
for k,x in enumerate(xs):
 box(d,(x,135,x+415,225),headers[k],size=25)
 box(d,(x,265,x+415,405),sen[k],fill='#e2f0d9',stroke='#2c7a30',size=24)
 box(d,(x,450,x+415,585),jun[k],fill='#fff4ce',stroke='#a76800',size=23)
 box(d,(x,630,x+415,750),res[k],fill='#f1eafa',stroke='#7221a4',size=24)
for y,t,col in [(325,'Senior','#2c7a30'),(500,'Junior','#a76800'),(675,'Результат','#7221a4')]:d.text((45,y),t,font=f(31),fill=col)
d.text((45,800),'184 ч senior × 30 + 32 ч junior × 12 = 5904 BYN  (+6,96 % к P1)',font=f(29),fill='#19385f')
d.text((45,850),'В 72 ч senior итерации 3 включены 8 ч наставничества. Резерв итерации 3: 0 ч.',font=f(25),fill='#333333')
im.save(P/'plan.png')
