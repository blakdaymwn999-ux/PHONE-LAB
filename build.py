from pathlib import Path

Path("www/index.html").write_text(r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<meta name="theme-color" content="#07111e">
<title>PHONE LAB</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#07111e;color:#edf5ff;font-family:Arial;padding:18px 15px 90px}
header{display:flex;justify-content:space-between;align-items:center}
.logo{font-size:24px;color:#55caff;font-weight:bold}
button,select{background:#142b40;color:white;border:1px solid #31516a;padding:13px;border-radius:12px}
.hero{margin-top:23px;padding:23px;border-radius:23px;background:linear-gradient(135deg,#145579,#101c34);border:1px solid #285779}
.hero h1{font-size:28px}.hero p{line-height:1.9;color:#c0d4e5}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.card{background:#10263a;border:1px solid #294963;padding:16px;border-radius:17px;text-align:right;min-height:135px}
.card h3{font-size:15px}.card p{font-size:12px;color:#a9c4d9}
section{display:none}section.active{display:block}
.panel{background:#102235;border:1px solid #294963;padding:16px;border-radius:17px;margin-top:15px}
nav{position:fixed;bottom:0;left:0;right:0;background:#0b1928;display:flex;justify-content:space-around;padding:10px 0}
nav button{border:0;background:none;font-size:11px;padding:8px}
#viewer{height:290px;background:#0d1c2c;border-radius:18px;margin-top:15px;overflow:hidden}
#viewer canvas{display:block}
.action{width:100%;margin-top:10px;background:#14648b}
select{width:100%;margin:10px 0}
</style>
</head>
<body>
<header><div class="logo">◈ PHONE LAB</div><button id="language">EN</button></header>
<main>
<section id="home" class="active">
<div class="hero">
<small data-ar="المختبر الرقمي لصيانة الهواتف" data-en="DIGITAL PHONE REPAIR LAB">المختبر الرقمي لصيانة الهواتف</small>
<h1 data-ar="اكتشف هاتفك من الداخل" data-en="Explore Your Phone Inside">اكتشف هاتفك من الداخل</h1>
<p data-ar="تعلم تفكيك الهواتف وتركيبها وفهم المكونات وتشخيص الأعطال في مختبر تفاعلي." data-en="Learn phone disassembly, components and fault diagnosis in an interactive lab.">تعلم تفكيك الهواتف وتركيبها وفهم المكونات وتشخيص الأعطال في مختبر تفاعلي.</p>
<button onclick="show('lab')" data-ar="ابدأ المختبر ←" data-en="Enter Lab →">ابدأ المختبر ←</button>
</div>
<h2 data-ar="أقسام المختبر" data-en="Lab sections">أقسام المختبر</h2>
<div class="grid">
<button class="card" onclick="show('lab')">📱<h3 data-ar="التفكيك ثلاثي الأبعاد" data-en="3D Disassembly">التفكيك ثلاثي الأبعاد</h3><p data-ar="استكشف أجزاء الهاتف" data-en="Explore phone parts">استكشف أجزاء الهاتف</p></button>
<button class="card" onclick="show('devices')">📚<h3 data-ar="مكتبة الأجهزة" data-en="Device Library">مكتبة الأجهزة</h3><p data-ar="الشركات والموديلات" data-en="Brands and models">الشركات والموديلات</p></button>
<button class="card" onclick="show('repair')">🛠️<h3 data-ar="الصيانة والتشخيص" data-en="Repair and Diagnosis">الصيانة والتشخيص</h3><p data-ar="تعلم كشف الأعطال" data-en="Learn fault diagnosis">تعلم كشف الأعطال</p></button>
<button class="card" onclick="show('academy')">🎓<h3 data-ar="أكاديمية التدريب" data-en="Training Academy">أكاديمية التدريب</h3><p data-ar="دروس واختبارات" data-en="Lessons and quizzes">دروس واختبارات</p></button>
</div>
</section>
<section id="lab">
<h2 data-ar="مختبر التفكيك ثلاثي الأبعاد" data-en="3D Disassembly Lab">مختبر التفكيك ثلاثي الأبعاد</h2>
<p data-ar="اسحب النموذج لتدويره ثم اختر أحد المكونات." data-en="Drag to rotate, then select a component.">اسحب النموذج لتدويره ثم اختر أحد المكونات.</p>
<div id="viewer"></div>
<div class="grid">
<button class="card" onclick="layer(0)">📱<h3 data-ar="الهاتف كاملاً" data-en="Full phone">الهاتف كاملاً</h3></button>
<button class="card" onclick="layer(1)">🔋<h3 data-ar="البطارية" data-en="Battery">البطارية</h3></button>
<button class="card" onclick="layer(2)">🧠<h3 data-ar="اللوحة الأم" data-en="Mainboard">اللوحة الأم</h3></button>
<button class="card" onclick="layer(3)">📷<h3 data-ar="الكاميرا" data-en="Camera">الكاميرا</h3></button>
</div>
<div class="panel" id="partinfo">اختر مكوناً لمعرفة وظيفته.</div>
</section>
<section id="devices">
<h2 data-ar="مكتبة الأجهزة" data-en="Device Library">مكتبة الأجهزة</h2>
<div class="panel"><p data-ar="اختر الشركة لعرض عائلات أجهزتها." data-en="Choose a brand to see device families.">اختر الشركة لعرض عائلات أجهزتها.</p>
<select id="brand"><option>Samsung</option><option>Apple</option><option>Xiaomi</option><option>HONOR</option><option>Huawei</option><option>OPPO</option><option>Google</option></select>
<button class="action" onclick="models()" data-ar="عرض الموديلات" data-en="Show models">عرض الموديلات</button><div id="models"></div></div>
</section>
<section id="repair">
<h2 data-ar="تشخيص الأعطال" data-en="Fault Diagnosis">تشخيص الأعطال</h2>
<div class="panel"><p data-ar="اختر المشكلة لعرض خطوات الفحص الأولية." data-en="Choose a symptom for initial checks.">اختر المشكلة لعرض خطوات الفحص الأولية.</p>
<select id="fault"><option value="power">الهاتف لا يعمل</option><option value="charge">لا يشحن</option><option value="screen">الشاشة سوداء</option><option value="heat">ارتفاع الحرارة</option></select>
<button class="action" onclick="diagnose()" data-ar="ابدأ التشخيص" data-en="Start diagnosis">ابدأ التشخيص</button><p id="diagnosis"></p></div>
</section>
<section id="academy">
<h2 data-ar="أكاديمية PHONE LAB" data-en="PHONE LAB Academy">أكاديمية PHONE LAB</h2>
<div class="panel"><h3 data-ar="الدرس الأول: السلامة" data-en="Lesson 1: Safety">الدرس الأول: السلامة</h3>
<p data-ar="افصل الطاقة قبل الصيانة. لا تثقب البطارية أو تثنها أو تسخنها مباشرة. استخدم أدوات عزل وحماية من الكهرباء الساكنة." data-en="Disconnect power before repair. Never puncture, bend or directly heat a battery. Use insulated tools and ESD protection.">افصل الطاقة قبل الصيانة. لا تثقب البطارية أو تثنها أو تسخنها مباشرة.</p>
<button class="action" onclick="quiz()" data-ar="اختبر معلوماتك" data-en="Take quiz">اختبر معلوماتك</button><div id="quiz"></div></div>
</section>
</main>
<nav>
<button onclick="show('home')">⌂<br><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></button>
<button onclick="show('lab')">◈<br><span data-ar="المختبر" data-en="Lab">المختبر</span></button>
<button onclick="show('devices')">▦<br><span data-ar="الأجهزة" data-en="Devices">الأجهزة</span></button>
<button onclick="show('repair')">⚒<br><span data-ar="الصيانة" data-en="Repair">الصيانة</span></button>
<button onclick="show('academy')">♧<br><span data-ar="التدريب" data-en="Academy">التدريب</span></button>
</nav>
<script>
let english=false;
function show(id){document.querySelectorAll('main section').forEach(s=>s.classList.remove('active'));document.getElementById(id).classList.add('active');if(id==='lab')init3d()}
document.getElementById('language').onclick=()=>{english=!english;document.documentElement.lang=english?'en':'ar';document.documentElement.dir=english?'ltr':'rtl';document.getElementById('language').textContent=english?'AR':'EN';document.querySelectorAll('[data-ar]').forEach(e=>e.textContent=e.dataset[english?'en':'ar'])};
const details=[['الهاتف كاملاً','نموذج تعليمي مبسط لطبقات الهاتف.'],['البطارية','تخزن الطاقة الكهربائية. تجنب ثقبها أو ثنيها.'],['اللوحة الأم','تحتوي دوائر المعالجة والطاقة والاتصال.'],['الكاميرا','تلتقط الصور والفيديو.']];
function layer(n){document.getElementById('partinfo').innerHTML='<b>'+details[n][0]+'</b><p>'+details[n][1]+'</p>';if(window.setLayer)setLayer(n)}
function models(){let b=document.getElementById('brand').value;let data={Samsung:['Galaxy S','Galaxy A','Galaxy Z'],Apple:['iPhone 17','iPhone 16','iPhone 15'],Xiaomi:['Xiaomi Series','Redmi Note'],HONOR:['Magic Series','X Series'],Huawei:['P Series','Mate Series'],OPPO:['Reno Series','Find X'],Google:['Pixel Series']};document.getElementById('models').innerHTML=data[b].map(x=>'<p>'+b+' '+x+'</p>').join('')}
function diagnose(){let f=document.getElementById('fault').value;let d={power:'افحص الشاحن والكابل ومقبس الطاقة. لا تفتح الجهاز قبل فصل الطاقة.',charge:'جرّب كابلاً وشاحناً موثوقين وافحص المنفذ بصرياً دون إدخال معدن.',screen:'تحقق من الشحن وإعادة التشغيل وافحص الشاشة خارجياً.',heat:'أوقف الاستخدام وافصل الشاحن. إذا انتفخت البطارية أو ظهر دخان ابتعد واطلب فني مختص.'};document.getElementById('diagnosis').textContent=d[f]}
function quiz(){document.getElementById('quiz').innerHTML='<p>ما أول خطوة قبل الصيانة؟</p><button class="action" onclick="alert(\'إجابة صحيحة\')">فصل الطاقة</button><button class="action" onclick="alert(\'حاول مرة أخرى\')">تسخين البطارية</button>'}
</script>
<script type="module">
import * as THREE from 'three';
let scene,camera,renderer,group,started=false;
window.init3d=()=>{
if(started)return;
let el=document.getElementById('viewer');if(!el)return;
started=true;scene=new THREE.Scene();
camera=new THREE.PerspectiveCamera(45,el.clientWidth/el.clientHeight,.1,100);camera.position.set(4,4,7);
renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(el.clientWidth,el.clientHeight);el.appendChild(renderer.domElement);
scene.add(new THREE.HemisphereLight(0xffffff,0x29445b,2));
let light=new THREE.DirectionalLight(0xffffff,3);light.position.set(4,7,5);scene.add(light);
group=new THREE.Group();scene.add(group);
function part(x,y,z,w,h,d,color){let m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color,metalness:.35,roughness:.35}));m.position.set(x,y,z);group.add(m)}
part(0,0,0,2.5,.16,4.8,0x42627c);
part(0,.15,0,2.3,.08,4.5,0x168ac0);
part(0,.38,0,1.2,.12,2,0x39a879);
part(0,.55,-1.3,1.1,.12,1.5,0x26735e);
part(.65,.55,-1.8,.5,.15,.5,0x101827);
let down=false,last=0;
renderer.domElement.onpointerdown=e=>{down=true;last=e.clientX};
renderer.domElement.onpointerup=()=>down=false;
renderer.domElement.onpointercancel=()=>down=false;
renderer.domElement.onpointermove=e=>{if(down){group.rotation.y+=(e.clientX-last)*.01;last=e.clientX}};
window.setLayer=n=>group.children.forEach((o,i)=>o.visible=n===0||i===[2,3,4][n-1]);
function animate(){requestAnimationFrame(animate);renderer.render(scene,camera)}animate();
};
</script>
</body></html>''', encoding="utf-8")
print("PHONE LAB interface built")
