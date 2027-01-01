#!/usr/bin/env python3
"""Generate NezhaIcons packages from one canonical icon registry."""
import colorsys, importlib.util, json, os, re, shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Glyphs: original geometric stroke paths on a 24x24 grid.
G={
'home':'M4 11 12 4l8 7v9h-6v-6H10v6H4z','user':'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-7 8c1-4 4-6 7-6s6 2 7 6',
'users':'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm-6 9c.8-3.5 3-5 6-5s5.2 1.5 6 5M16 4.5a3.5 3.5 0 0 1 0 6.6M18.5 15.3c1.6.7 2.7 2.2 3.2 4.7',
'calendar':'M5 6h14v14H5zM5 10h14M8 3v4M16 3v4M8 14h3M13 14h3M8 17h3','clock':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-13v5l3.5 2',
'check':'m4.5 12.5 5 5L19.5 7','x':'M6 6l12 12M18 6 6 18','plus':'M12 5v14M5 12h14','minus':'M5 12h14',
'search':'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Zm5.5-1.5L21 21','gear':'M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm0-10v3M12 16v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2',
'bell':'M6 16v-5a6 6 0 0 1 12 0v5l1.5 3h-15zM10 21a2.2 2.2 0 0 0 4 0','mail':'M3 6h18v12H3zM4 7l8 6 8-6',
'phone':'M6 3h4l1.5 5L9 10a13 13 0 0 0 5 5l2-2.5 5 1.5v4a2 2 0 0 1-2 2C10 19.5 4.5 14 4 5a2 2 0 0 1 2-2Z',
'chat':'M4 5h16v11H9l-5 4zM8 9h8M8 12h5','heart':'M12 20.5C6 16.5 3.5 13.2 3.5 9.8A4.6 4.6 0 0 1 12 6a4.6 4.6 0 0 1 8.5 3.8c0 3.4-2.5 6.7-8.5 10.7Z',
'star':'m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z','shield':'M12 3 5 5.5V11c0 5 3 8.2 7 10 4-1.8 7-5 7-10V5.5z',
'lock':'M6 11h12v9H6zM9 11V8a3 3 0 0 1 6 0v3M12 15v2','camera':'M4 8h3l2-3h6l2 3h3v11H4zM12 16a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z',
'image':'M4 5h16v14H4zM7 16l4-5 3 3 2.5-2.5L20 16M8.5 9h.01','video':'M4 7h11v10H4zM15 10.5 20 7v10l-5-3.5',
'music':'M9 18V6l10-2v11M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm10-3a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z','file':'M7 3h7l4 4v14H7zM14 3v4h4M10 12h5M10 16h5',
'folder':'M3 7a2 2 0 0 1 2-2h4l2 3h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z','download':'M12 4v11m0 0 4.5-4.5M12 15 7.5 10.5M4 20h16',
'upload':'M12 15V4m0 0L7.5 8.5M12 4l4.5 4.5M4 20h16','trash':'M5 6h14M9 6V4h6v2m-8 0 1 14h8l1-14M10 10v6M14 10v6',
'pencil':'m14.5 5.5 4 4L9 19H5v-4zM12.5 7.5l4 4','eye':'M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Zm9.5 3a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z',
'pin':'M12 21s-6.5-5.4-6.5-10.5a6.5 6.5 0 0 1 13 0C18.5 15.6 12 21 12 21Zm0-8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z',
'wallet':'M4 7h15a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H4zM4 7V6a2 2 0 0 1 2-2h12M16.5 14h.01','card':'M3 6h18v12H3zM3 10h18M6.5 15h4',
'chart':'M4 20V10M10 20V4M16 20v-8M21 20H3','book':'M6 3h13v18H6zM6 3v18M9 7h7M9 11h5','cap':'m12 5 10 4.5L12 14 2 9.5zM6 11.5V16c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5M22 9.5V15',
'cross':'M9 4h6v5h5v6h-5v5H9v-5H4V9h5z','car':'M5 16 6.5 9h11L19 16M4 16h16v4h-2.5M4 20h2.5m11 0H15M7.5 18h.01M16.5 18h.01M7 12h10',
'plane':'M3 12 21 4l-5.5 16-4-6.5zM11.5 13.5 21 4','train':'M6 4h12v11H6zM6 11h12M8.5 18 6 21M15.5 18 18 21M9 13.5h.01M15 13.5h.01',
'bike':'M6 17a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm12 0a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM6 13.5 10 7h4l4 6.5M10 7 8.5 13.5h5',
'leaf':'M5 19C5 11 11 5 20 4c0 9-6 15-14 15M5 19c2-5 6-9 10-11','sun':'M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10Zm0-14v2M12 19v2M3 12h2M19 12h2M5.5 5.5l1.4 1.4M17 17l1.4 1.4M18.5 5.5 17 7M7 17l-1.4 1.4',
'moon':'M20 15.5A8.5 8.5 0 1 1 8.5 4a7 7 0 0 0 11.5 11.5Z','cloud':'M7 18h10a4.5 4.5 0 0 0 .8-8.9A6 6 0 0 0 6.2 11 3.8 3.8 0 0 0 7 18Z',
'coffee':'M5 9h12v6a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5zM17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3.5c0 1.5-1 1.5-1 3M12 3.5c0 1.5-1 1.5-1 3',
'food':'M7 3v8M4.5 3v4a2.5 2.5 0 0 0 5 0V3M7 11v10M17 3c-1.7 2-2 5 0 7v11M17 3v18','ball':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm-9-9h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18',
'trophy':'M7 4h10v5a5 5 0 0 1-10 0zM7 6H4a3 3 0 0 0 3.4 3M17 6h3a3 3 0 0 1-3.4 3M12 14v4M8.5 20h7M10 18h4',
'code':'m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16','database':'M12 8c4.4 0 8-1.1 8-2.5S16.4 3 12 3 4 4.1 4 5.5 7.6 8 12 8Zm8-2.5V12c0 1.4-3.6 2.5-8 2.5S4 13.4 4 12V5.5M20 12v6.5c0 1.4-3.6 2.5-8 2.5S4 19.9 4 18.5V12',
'wifi':'M3 10a13 13 0 0 1 18 0M6.5 13.5a8 8 0 0 1 11 0M10 17a3.5 3.5 0 0 1 4 0M12 20h.01','battery':'M3 8h15v8H3zM21 11v2M6.5 11v2M10 11v2M13.5 11v2',
'globe':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM3 12h18M12 3c2.7 2.7 4 5.8 4 9s-1.3 6.3-4 9c-2.7-2.7-4-5.8-4-9s1.3-6.3 4-9Z',
'building':'M6 21V4h9v17M15 9h4v12M3 21h18M9 8h3M9 12h3M9 16h3','briefcase':'M4 8h16v11H4zM9 8V6a3 3 0 0 1 3-3v0a3 3 0 0 1 3 3v2M4 13h16M10 13v2h4v-2',
'cart':'M3 4h3l2.5 11h10L21 8H7M10 20a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm8 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z',
'gift':'M4 11h16v9H4zM12 11v9M4 7h16v4H4zM12 7a3 3 0 1 1 3-3c0 2-3 3-3 3Zm0 0a3 3 0 1 0-3-3c0 2 3 3 3 3Z','key':'M14.5 14.5A5 5 0 1 1 17 8l4-4-2.5-.5L20 6l-2.5 1L19 9.5l-4.5 5ZM8 13h.01',
'tag':'M4 4h7l9 9-7 7-9-9zM8 8h.01','layers':'m12 3 9 5-9 5-9-5zM3.5 12.5 12 17l8.5-4.5M3.5 16.5 12 21l8.5-4.5',
'grid':'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z','list':'M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01',
'filter':'M4 5h16l-6.5 8v5.5L10 20v-7z','refresh':'M20 12a8 8 0 1 1-2.3-5.6M20 3v5h-5','share':'M12 15V4m0 0L8 8m4-4 4 4M5 13v7h14v-7',
'bookmark':'M7 4h10v16l-5-3.5L7 20z','flag':'M6 21V4h11l-2.5 4L17 12H6','info':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-8v5M12 8h.01',
'warning':'M12 4 2.5 20h19zM12 10v4.5M12 17.5h.01','help':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm-3-12a3 3 0 1 1 4.5 2.3c-1 .6-1.5 1.2-1.5 2.7M12 17.5h.01',
'logout':'M10 5H5v14h5M14 8l4 4-4 4M18 12H9','login':'M14 5h5v14h-5M10 8 6 12l4 4M6 12h9','finger':'M7 11a5 5 0 0 1 10 0v4a8 8 0 0 1-2 5M9.5 11a2.5 2.5 0 0 1 5 0v5M12 11v7M5 10a7 7 0 0 1 14 0',
'face':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM8.5 10h.01M15.5 10h.01M8.5 15a5 5 0 0 0 7 0','qr':'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h3v3h-3zM20 14v.01M14 20h.01M20 20v.01',
'printer':'M7 8V4h10v4M5 8h14v8h-3M5 16H5m2 0v4h10v-4M7 16h10','mic':'M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3Zm-6-3a6 6 0 0 0 12 0M12 18v3',
'speaker':'M4 10v4h4l6 5V5l-6 5zM17 9a4.5 4.5 0 0 1 0 6M19.5 6.5a8.5 8.5 0 0 1 0 11','headphones':'M5 15v-3a7 7 0 0 1 14 0v3M5 15h3v5H6a2 2 0 0 1-2-2zM19 15h-3v5h2a2 2 0 0 0 2-2z',
'play':'M8 5v14l11-7z','pause':'M8 5v14M16 5v14','zap':'M13 2 5 13h6l-1 9 8-11h-6z','thermo':'M10 4a2 2 0 0 1 4 0v9.3a4.5 4.5 0 1 1-4 0zM12 9v7',
'pill':'m10.5 4.5 9 9a4.2 4.2 0 0 1-6 6l-9-9a4.2 4.2 0 0 1 6-6Zm-1.5 6 6 6','bank':'M4 9 12 4l8 5M5 9v9M9.5 9v9M14.5 9v9M19 9v9M3 21h18M3 9h18',
'receipt':'M6 3h12v18l-2-1.5L14 21l-2-1.5L10 21l-2-1.5L6 21zM9 8h6M9 12h6','percent':'M18 5 6 19M7.5 9a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Zm9 11a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z',
'trend':'M4 19 9 12l4 3 6-8M15 7h4v4','money':'M3 7h18v10H3zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM6 10h.01M18 14h.01',
'school':'M4 10 12 5l8 5M6 10v9M18 10v9M10 19v-5h4v5M3 21h18','arrow':'M5 12h14m-6-6 6 6-6 6','back':'M19 12H5m6-6-6 6 6 6',
'up':'M12 19V5m-6 6 6-6 6 6','down':'M12 5v14m6-6-6 6-6-6','copy':'M9 9h11v11H9zM5 15H4V4h11v1','save':'M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6',
'link':'M10 14a4 4 0 0 0 6 0l3-3a4 4 0 1 0-6-6l-1.5 1.5M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 1 0 6 6l1.5-1.5','send':'m21 3-9.5 9.5M21 3l-6.8 18-2.7-8.5L3 9.8z',
}
CATS={
'ui':('home search gear bell check x plus minus arrow back up down copy save link send filter list grid layers refresh share bookmark flag info warning help eye download upload trash pencil'.split()),
'absensi':['attendance-check','attendance-clock','attendance-calendar','attendance-face','attendance-fingerprint','attendance-location','attendance-qr','attendance-late','attendance-leave','attendance-sick','attendance-overtime','attendance-break','attendance-shift','attendance-schedule','attendance-recap','attendance-approve','attendance-reject','attendance-history','attendance-reminder','attendance-report'],
'bisnis':['business-building','business-briefcase','business-meeting','business-contract','business-target','business-growth','business-presentation','business-team','business-client','business-project','business-task','business-deadline','business-idea','business-handshake','business-office','business-department','business-branch','business-manager','business-employee','business-partner'],
'sosial':['social-chat','social-heart','social-like','social-comment','social-share','social-follow','social-group','social-community','social-message','social-call','social-video-call','social-profile','social-friends','social-mention','social-hashtag','social-story','social-live','social-post','social-reaction','social-notification'],
'media':['media-camera','media-image','media-video','media-music','media-play','media-pause','media-mic','media-speaker','media-headphones','media-gallery','media-film','media-podcast','media-radio','media-tv','media-stream','media-record','media-volume','media-playlist','media-album','media-subtitle'],
'keuangan':['finance-wallet','finance-card','finance-bank','finance-money','finance-receipt','finance-invoice','finance-percent','finance-chart','finance-trend','finance-salary','finance-tax','finance-loan','finance-saving','finance-invest','finance-budget','finance-payment','finance-transfer','finance-qr-pay','finance-cash','finance-audit'],
'pendidikan':['education-book','education-cap','education-school','education-class','education-exam','education-grade','education-library','education-teacher','education-student','education-course','education-lesson','education-homework','education-certificate','education-research','education-science','education-math','education-language','education-history','education-art','education-sport'],
'kesehatan':['health-cross','health-heart','health-pill','health-doctor','health-hospital','health-clinic','health-thermo','health-vaccine','health-lab','health-blood','health-brain','health-eye','health-tooth','health-bone','health-ambulance','health-mask','health-vitamin','health-fitness','health-sleep','health-water'],
'transportasi':['transport-car','transport-plane','transport-train','transport-bike','transport-bus','transport-ship','transport-taxi','transport-motor','transport-truck','transport-map','transport-route','transport-fuel','transport-parking','transport-ticket','transport-compass','transport-traffic','transport-bridge','transport-airport','transport-station','transport-delivery'],
'teknologi':['tech-code','tech-database','tech-wifi','tech-battery','tech-globe','tech-cloud','tech-server','tech-mobile','tech-laptop','tech-ai','tech-robot','tech-chip','tech-security','tech-password','tech-qr','tech-bluetooth','tech-usb','tech-printer','tech-keyboard','tech-mouse'],
'alam':['nature-leaf','nature-sun','nature-moon','nature-cloud','nature-rain','nature-tree','nature-flower','nature-mountain','nature-sea','nature-river','nature-fire','nature-snow','nature-wind','nature-earth','nature-star','nature-rainbow','nature-forest','nature-beach','nature-volcano','nature-animal'],
'makanan':['food-coffee','food-rice','food-noodle','food-bread','food-cake','food-fruit','food-vegetable','food-meat','food-fish','food-drink','food-tea','food-milk','food-egg','food-cheese','food-pizza','food-burger','food-soup','food-dessert','food-spice','food-restaurant'],
'olahraga':['sport-ball','sport-trophy','sport-medal','sport-run','sport-swim','sport-cycle','sport-gym','sport-yoga','sport-boxing','sport-football','sport-basket','sport-tennis','sport-badminton','sport-volley','sport-golf','sport-climb','sport-ski','sport-surf','sport-archery','sport-chess'],
}
# glyph assignment heuristics
KEY=[('face','face'),('fingerprint','finger'),('qr','qr'),('location','pin'),('map','pin'),('route','pin'),('calendar','calendar'),('schedule','calendar'),('clock','clock'),('late','clock'),('break','coffee'),('leave','mail'),('sick','cross'),('overtime','zap'),('approve','check'),('reject','x'),('history','refresh'),('reminder','bell'),('report','chart'),('recap','chart'),('shift','refresh'),('attendance','check'),('building','building'),('office','building'),('branch','building'),('briefcase','briefcase'),('meeting','users'),('team','users'),('client','user'),('employee','user'),('manager','user'),('partner','users'),('contract','file'),('target','star'),('growth','trend'),('presentation','chart'),('project','folder'),('task','list'),('deadline','clock'),('idea','zap'),('handshake','users'),('department','layers'),('chat','chat'),('message','chat'),('comment','chat'),('heart','heart'),('like','heart'),('reaction','heart'),('share','share'),('follow','plus'),('group','users'),('community','users'),('call','phone'),('profile','user'),('friends','users'),('mention','mail'),('hashtag','grid'),('story','image'),('live','video'),('post','file'),('notification','bell'),('camera','camera'),('image','image'),('gallery','image'),('video','video'),('film','video'),('stream','video'),('record','video'),('music','music'),('podcast','mic'),('radio','speaker'),('tv','video'),('play','play'),('pause','pause'),('mic','mic'),('speaker','speaker'),('headphones','headphones'),('volume','speaker'),('playlist','list'),('album','music'),('subtitle','file'),('wallet','wallet'),('card','card'),('bank','bank'),('money','money'),('cash','money'),('salary','money'),('receipt','receipt'),('invoice','receipt'),('percent','percent'),('chart','chart'),('trend','trend'),('tax','percent'),('loan','card'),('saving','wallet'),('invest','trend'),('budget','chart'),('payment','card'),('transfer','share'),('audit','search'),('book','book'),('library','book'),('cap','cap'),('school','school'),('class','users'),('exam','file'),('grade','star'),('teacher','user'),('student','user'),('course','book'),('lesson','book'),('homework','file'),('certificate','award' if False else 'star'),('research','search'),('science','zap'),('math','percent'),('language','globe'),('history','clock'),('art','image'),('sport','ball'),('cross','cross'),('pill','pill'),('doctor','user'),('hospital','building'),('clinic','building'),('thermo','thermo'),('vaccine','shield'),('lab','database'),('blood','heart'),('brain','zap'),('eye','eye'),('tooth','shield'),('bone','shield'),('ambulance','car'),('mask','shield'),('vitamin','pill'),('fitness','zap'),('sleep','moon'),('water','cloud'),('car','car'),('taxi','car'),('truck','car'),('bus','car'),('motor','bike'),('bike','bike'),('cycle','bike'),('plane','plane'),('airport','plane'),('train','train'),('station','train'),('ship','send'),('compass','globe'),('traffic','warning'),('bridge','layers'),('ticket','tag'),('fuel','zap'),('parking','pin'),('delivery','cart'),('code','code'),('database','database'),('wifi','wifi'),('battery','battery'),('globe','globe'),('cloud','cloud'),('server','database'),('mobile','phone'),('laptop','grid'),('ai','zap'),('robot','gear'),('chip','grid'),('security','shield'),('password','lock'),('bluetooth','wifi'),('usb','link'),('printer','printer'),('keyboard','grid'),('mouse','pin'),('leaf','leaf'),('tree','leaf'),('forest','leaf'),('flower','leaf'),('sun','sun'),('moon','moon'),('rain','cloud'),('snow','cloud'),('wind','cloud'),('mountain','trend'),('sea','cloud'),('river','cloud'),('beach','sun'),('fire','zap'),('volcano','warning'),('earth','globe'),('star','star'),('rainbow','sun'),('animal','heart'),('coffee','coffee'),('tea','coffee'),('drink','coffee'),('milk','coffee'),('rice','food'),('noodle','food'),('bread','food'),('cake','gift'),('dessert','gift'),('fruit','leaf'),('vegetable','leaf'),('meat','food'),('fish','food'),('egg','food'),('cheese','food'),('pizza','food'),('burger','food'),('soup','food'),('spice','zap'),('restaurant','food'),('ball','ball'),('football','ball'),('basket','ball'),('tennis','ball'),('badminton','ball'),('volley','ball'),('golf','ball'),('trophy','trophy'),('medal','trophy'),('run','zap'),('swim','cloud'),('gym','zap'),('yoga','heart'),('boxing','zap'),('climb','trend'),('ski','cloud'),('surf','cloud'),('archery','star'),('chess','grid')]
# Unique glyph per icon: load hand-designed per-category glyph files.
UNIQUE={}
for _letter in 'abcdef':
    _spec=importlib.util.spec_from_file_location(f'glyphs_{_letter}', os.path.join(ROOT,'tools',f'glyphs-{_letter}.py'))
    _mod=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
    UNIQUE.update(getattr(_mod,f'GLYPHS_{_letter.upper()}'))
def unique_colors(index):
    # Golden-angle hue spread: every icon gets its own gradient pair.
    hue=(index*137.508)%360
    def hexcol(h,sat,light):
        r,g,b=colorsys.hls_to_rgb((h%360)/360,light,sat)
        return '#%02x%02x%02x'%(round(r*255),round(g*255),round(b*255))
    return [hexcol(hue,.82,.62),hexcol(hue+28,.85,.42)]
icons=[]; _idx=0
for ci,(cat,names) in enumerate(CATS.items()):
 for i,name in enumerate(names):
  if name in UNIQUE:
      path=UNIQUE[name]; glyph=name
  elif name in G:
      path=G[name]; glyph=name
  else:
      raise SystemExit(f'missing unique glyph for {name}')
  icons.append({'name':name,'category':cat,'glyph':glyph,'path':path,'colors':unique_colors(_idx)}); _idx+=1
assert len(icons)==len(set(x['name'] for x in icons)), 'duplicate names'
assert len(icons)==len(set(x['path'] for x in icons)), 'duplicate glyph paths: '+str([x['name'] for x in icons if [y['path'] for y in icons].count(x['path'])>1])
assert len(icons)==len(set(tuple(x['colors']) for x in icons)), 'duplicate color pairs'

def svg(ic,size=48):
 a,b=ic['colors']; gid='g'+re.sub(r'[^a-z0-9]','',ic['name'])
 return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 48 48" role="img" aria-label="{ic['name']}"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" fill="url(#{gid})"/><rect x="5.2" y="4.2" width="37.6" height="37.6" rx="10" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.4"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.35))"><path d="{ic['path']}"/></g></svg>'''
def write(p,s):
 os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)
data=json.dumps(icons,ensure_ascii=False,indent=1)
# core
write(f'{ROOT}/packages/core/package.json',json.dumps({'name':'@nezha/icons','version':'0.2.0','type':'module','main':'dist/index.js','types':'dist/index.d.ts','exports':{'.':'./dist/index.js','./icons.json':'./icons.json'},'license':'MIT'},indent=2))
write(f'{ROOT}/packages/core/icons.json',data)
write(f'{ROOT}/packages/core/src/index.ts',f"export interface NezhaIconData{{name:string;category:string;glyph:string;path:string;colors:[string,string]}}\nexport const icons:NezhaIconData[]={data};\nexport const iconNames=icons.map(i=>i.name);\nexport function getIcon(name:string){{return icons.find(i=>i.name===name)}}\nexport function iconSvg(name:string,size=48){{const ic=getIcon(name);if(!ic)throw new Error('Unknown NezhaIcon: '+name);const gid='g'+name.replace(/[^a-z0-9]/g,'');return `<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"${{size}}\" height=\"${{size}}\" viewBox=\"0 0 48 48\"><defs><linearGradient id=\"${{gid}}\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"${{ic.colors[0]}}\"/><stop offset=\"1\" stop-color=\"${{ic.colors[1]}}\"/></linearGradient></defs><ellipse cx=\"24\" cy=\"43\" rx=\"15\" ry=\"3\" fill=\"#000\" opacity=\".18\"/><rect x=\"4\" y=\"3\" width=\"40\" height=\"40\" rx=\"11\" fill=\"url(#${{gid}})\"/><rect x=\"5.2\" y=\"4.2\" width=\"37.6\" height=\"37.6\" rx=\"10\" fill=\"none\" stroke=\"#fff\" stroke-opacity=\".55\" stroke-width=\"1.4\"/><ellipse cx=\"24\" cy=\"12\" rx=\"16\" ry=\"7\" fill=\"#fff\" opacity=\".28\"/><g transform=\"translate(11 11) scale(1.083)\" fill=\"none\" stroke=\"#fff\" stroke-width=\"2.1\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"${{ic.path}}\"/></g></svg>`}}\n")
# framework packages share data file
for pkg in ['react','vue','svelte']:
 write(f'{ROOT}/packages/{pkg}/package.json',json.dumps({'name':f'@nezha/icons-{pkg}','version':'0.2.0','type':'module','main':'dist/index.js','types':'dist/index.d.ts','license':'MIT','peerDependencies':{pkg:'*'}},indent=2))
 write(f'{ROOT}/packages/{pkg}/src/icons.ts',f"export const icons={data} as const;\nexport type NezhaIconName=typeof icons[number]['name'];\n")
write(f'{ROOT}/packages/react/src/index.tsx',"""import React from 'react';import {icons,NezhaIconName} from './icons';
export type {NezhaIconName};export {icons};
export function NezhaIcon({name,size=48,...props}:{name:NezhaIconName;size?:number}&React.SVGProps<SVGSVGElement>){
 const ic=icons.find(i=>i.name===name)!;const gid='nz'+name.replace(/[^a-z0-9]/g,'');
 return <svg width={size} height={size} viewBox="0 0 48 48" role="img" aria-label={name} {...props}><defs><linearGradient id={gid} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={ic.colors[0]}/><stop offset="1" stopColor={ic.colors[1]}/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" fill={`url(#${gid})`}/><rect x="5.2" y="4.2" width="37.6" height="37.6" rx="10" fill="none" stroke="#fff" strokeOpacity=".55" strokeWidth="1.4"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" strokeWidth="2.1" strokeLinecap="round" strokeLinejoin="round"><path d={ic.path}/></g></svg>}
export default NezhaIcon;
""")
write(f'{ROOT}/packages/vue/src/NezhaIcon.vue',"""<script setup lang="ts">import {computed} from 'vue';import {icons} from './icons';
const props=withDefaults(defineProps<{name:string;size?:number}>(),{size:48});
const ic=computed(()=>icons.find(i=>i.name===props.name));const gid=computed(()=>'nz'+props.name.replace(/[^a-z0-9]/g,''));</script>
<template><svg v-if="ic" :width="size" :height="size" viewBox="0 0 48 48" role="img" :aria-label="name"><defs><linearGradient :id="gid" x1="0" y1="0" x2="1" y2="1"><stop offset="0" :stop-color="ic.colors[0]"/><stop offset="1" :stop-color="ic.colors[1]"/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" :fill="`url(#${gid})`"/><rect x="5.2" y="4.2" width="37.6" height="37.6" rx="10" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.4"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path :d="ic.path"/></g></svg></template>
""")
write(f'{ROOT}/packages/vue/src/index.ts',"export {default as NezhaIcon} from './NezhaIcon.vue';export {icons} from './icons';export type {NezhaIconName} from './icons';\n")
write(f'{ROOT}/packages/svelte/src/NezhaIcon.svelte',"""<script lang="ts">import {icons} from './icons';export let name:string;export let size=48;$:ic=icons.find(i=>i.name===name);$:gid='nz'+name.replace(/[^a-z0-9]/g,'');</script>
{#if ic}<svg width={size} height={size} viewBox="0 0 48 48" role="img" aria-label={name}><defs><linearGradient id={gid} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color={ic.colors[0]}/><stop offset="1" stop-color={ic.colors[1]}/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" fill="url(#{gid})"/><rect x="5.2" y="4.2" width="37.6" height="37.6" rx="10" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.4"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d={ic.path}/></g></svg>{/if}
""")
write(f'{ROOT}/packages/svelte/src/index.ts',"export {default as NezhaIcon} from './NezhaIcon.svelte';export {icons} from './icons';\n")
# svg assets + android + ios
for ic in icons:
 write(f"{ROOT}/assets/svg/{ic['name']}.svg",svg(ic))
 write(f"{ROOT}/packages/ios/Sources/NezhaIcons/Resources/{ic['name']}.svg",svg(ic))
 a,b=ic['colors']
 write(f"{ROOT}/packages/android/src/main/res/drawable/ic_nezha_{ic['name'].replace('-','_')}.xml",f'''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="48dp" android:height="48dp" android:viewportWidth="48" android:viewportHeight="48"><path android:pathData="M15,3h18a11,11 0 0,1 11,11v18a11,11 0 0,1 -11,11H15A11,11 0 0,1 4,32V14A11,11 0 0,1 15,3z" android:fillColor="{b}"/><path android:pathData="M8,10a16,7 0 0,1 32,0a16,7 0 0,1 -32,0" android:fillColor="#47FFFFFF"/><group android:translateX="11" android:translateY="11" android:scaleX="1.083" android:scaleY="1.083"><path android:pathData="{ic['path']}" android:strokeColor="#FFFFFF" android:strokeWidth="2.1" android:strokeLineCap="round" android:strokeLineJoin="round" android:fillColor="#00000000"/></group></vector>\n''')
write(f'{ROOT}/packages/android/build.gradle.kts',"plugins { id(\"com.android.library\") }\nandroid { namespace=\"app.nezha.icons\"; compileSdk=35; defaultConfig { minSdk=24 } }\n")
write(f'{ROOT}/packages/android/src/main/java/app/nezha/icons/NezhaIcons.kt',"package app.nezha.icons\nobject NezhaIcons {\n val names=listOf("+','.join(json.dumps(i['name']) for i in icons)+")\n}\n")
write(f'{ROOT}/packages/ios/Package.swift','// swift-tools-version:5.9\nimport PackageDescription\nlet package=Package(name:"NezhaIcons",platforms:[.iOS(.v15)],products:[.library(name:"NezhaIcons",targets:["NezhaIcons"])],targets:[.target(name:"NezhaIcons",resources:[.process("Resources")])])\n')
write(f'{ROOT}/packages/ios/Sources/NezhaIcons/NezhaIcons.swift','import Foundation\npublic enum NezhaIcons { public static let names=['+','.join(json.dumps(i['name']) for i in icons)+']; public static func svgURL(_ name:String)->URL?{Bundle.module.url(forResource:name,withExtension:"svg")} }\n')
# gallery
write(f'{ROOT}/gallery/icons.json',data)
write(f'{ROOT}/gallery/index.html',"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NezhaIcons</title><style>body{font-family:Inter,system-ui,sans-serif;margin:0;background:#f6f7f9;color:#111}header{padding:32px;max-width:1200px;margin:auto}input,select{padding:12px 16px;border:1px solid #ddd;border-radius:999px;font-size:16px}main{max-width:1200px;margin:auto;padding:0 32px 48px;display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:14px}.card{background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:18px;text-align:center;transition:.2s}.card:hover{transform:translateY(-3px);box-shadow:0 12px 30px #0001}.name{font-size:12px;margin-top:10px;word-break:break-word}.cat{font-size:11px;color:#777}</style></head><body><header><h1>NezhaIcons</h1><p id="count"></p><input id="q" placeholder="Cari ikon..."> <select id="cat"><option value="">Semua kategori</option></select></header><main id="grid"></main><script>
let icons=[];const grid=document.getElementById('grid'),q=document.getElementById('q'),cat=document.getElementById('cat');
function svg(ic){const gid='g'+ic.name.replace(/[^a-z0-9]/g,'');return `<svg width="64" height="64" viewBox="0 0 48 48"><defs><linearGradient id="${gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${ic.colors[0]}"/><stop offset="1" stop-color="${ic.colors[1]}"/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" fill="url(#${gid})"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="${ic.path}"/></g></svg>`}
function render(){const f=icons.filter(i=>(!cat.value||i.category===cat.value)&&i.name.includes(q.value.toLowerCase()));document.getElementById('count').textContent=f.length+' ikon';grid.innerHTML=f.map(i=>`<div class="card" title="Klik untuk salin nama" onclick="navigator.clipboard.writeText('${i.name}')">${svg(i)}<div class="name">${i.name}</div><div class="cat">${i.category}</div></div>`).join('')}
fetch('icons.json').then(r=>r.json()).then(d=>{icons=d;[...new Set(d.map(i=>i.category))].forEach(c=>cat.innerHTML+=`<option>${c}</option>`);render()});q.oninput=render;cat.onchange=render;
</script></body></html>""")
write(f'{ROOT}/docs/icons.json',data)
shutil.copyfile(f'{ROOT}/gallery/index.html',f'{ROOT}/docs/index.html')
# root files
write(f'{ROOT}/package.json',json.dumps({'name':'nezha-icons','private':True,'version':'0.2.0','workspaces':['packages/*'],'scripts':{'generate':'python3 tools/generate.py','test':'node tools/test.mjs','gallery':'python3 -m http.server 4173 --directory gallery'}},indent=2))
write(f'{ROOT}/tools/test.mjs',"""import fs from 'node:fs';const icons=JSON.parse(fs.readFileSync('packages/core/icons.json'));const names=new Set(icons.map(i=>i.name));if(names.size!==icons.length)throw Error('duplicate names');if(new Set(icons.map(i=>i.path)).size!==icons.length)throw Error('duplicate glyph paths');if(new Set(icons.map(i=>i.colors.join(','))).size!==icons.length)throw Error('duplicate color pairs');for(const i of icons){for(const p of [`assets/svg/${i.name}.svg`,`packages/android/src/main/res/drawable/ic_nezha_${i.name.replaceAll('-','_')}.xml`,`packages/ios/Sources/NezhaIcons/Resources/${i.name}.svg`])if(!fs.existsSync(p))throw Error('missing '+p)}console.log(`OK ${icons.length} unique icons, ${new Set(icons.map(i=>i.category)).size} categories`);\n""")
write(f'{ROOT}/LICENSE',"MIT License\n\nCopyright (c) 2027 Nezha Valkyrie Soft\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files, to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies, subject to including this copyright and permission notice in all copies or substantial portions.\n\nTHE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND.\n")
cats=', '.join(sorted(set(i['category'] for i in icons)))
write(f'{ROOT}/README.md',f"""# NezhaIcons\n\nLibrary ikon 3D realistis vektor buatan sendiri: ubin bevel, gradient, gloss, rim-light, bayangan kontak, transparan. **{len(icons)} ikon unik** (glyph dan pasangan warna berbeda semua, terverifikasi tes) dalam kategori {cats}. Target jangka panjang 1000 ikon.\n\n## React\n```tsx\nimport {{ NezhaIcon }} from '@nezha/icons-react';\n<NezhaIcon name=\"attendance-check\" size={{48}} />\n```\n## Vue\n```vue\n<script setup>import {{ NezhaIcon }} from '@nezha/icons-vue';</script>\n<template><NezhaIcon name=\"attendance-check\" :size=\"48\" /></template>\n```\n## Svelte\n```svelte\n<script>import {{ NezhaIcon }} from '@nezha/icons-svelte';</script>\n<NezhaIcon name=\"attendance-check\" size={{48}} />\n```\n## Core / SVG string\n```ts\nimport {{ iconSvg, icons }} from '@nezha/icons';\nconst svg = iconSvg('attendance-check', 48);\n```\n## Android\nVector drawable `R.drawable.ic_nezha_attendance_check`, daftar nama di `NezhaIcons.names`.\n## iOS\nSwift Package `NezhaIcons`, `NezhaIcons.svgURL(\"attendance-check\")`.\n\n## Galeri\n`npm run gallery` lalu buka http://localhost:4173\n\n## Lisensi\nMIT. Ikon adalah karya vektor original Nezha Valkyrie Soft.\n""")
write(f'{ROOT}/.gitignore',"node_modules/\ndist/\n.DS_Store\n")
print(len(icons),'icons',len(set(i['category'] for i in icons)),'categories')
