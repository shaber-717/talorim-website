(function(){var f=document.getElementById('talorim-contact-form');if(!f)return;var M={"req":"გთხოვთ, მიუთითოთ სახელი, სწორი ელფოსტა, შეტყობინება და დაადასტუროთ თანხმობა.","ok":"გმადლობთ. თქვენი შეტყობინება მიღებულია და ჩვენი გუნდი მალე დაგიკავშირდებათ.","err":"შეტყობინება ვერ გაიგზავნა. გთხოვთ, სცადოთ ხელახლა ან მოგვწერეთ: <a href=\"mailto:corporate@talorim.com\">corporate@talorim.com</a>.","send":"გაგზავნა","sending":"იგზავნება…"};
var st=f.querySelector('.tcf-status'),b=f.querySelector('.tcf-btn');
function show(c,h){st.className='tcf-status '+c;st.innerHTML=h;}
f.addEventListener('submit',function(e){e.preventDefault();var v=function(n){return (f.elements[n].value||'').trim();};
if(v('website')){show('ok',M.ok);f.reset();return;}
var em=v('email');if(!v('full_name')||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)||!v('message')||!f.elements['consent'].checked){show('err',M.req);return;}
var body='Name: '+v('full_name')+'\nEmail: '+em+'\nPhone: '+(v('phone')||'-')+'\nCompany: '+(v('company')||'-')+'\nTopic: '+v('topic')+'\nLanguage: KA\nPage: '+location.href+'\n\n'+v('message');
var fd=new URLSearchParams();fd.append('sender',em);fd.append('subject','Website inquiry: '+v('topic')+' ('+v('full_name')+')');fd.append('message',body);
var h={'Accept':'application/json','Content-Type':'application/x-www-form-urlencoded'};var tk=window.csrf_token||(window.frappe&&frappe.csrf_token);if(tk&&tk!=='{{ csrf_token }}')h['X-Frappe-CSRF-Token']=tk;
b.disabled=true;b.textContent=M.sending;st.className='tcf-status';st.innerHTML='';
fetch('/api/method/erpnext.templates.utils.send_message',{method:'POST',headers:h,body:fd.toString(),credentials:'same-origin'}).then(function(r){if(!r.ok)throw new Error(r.status);show('ok',M.ok);f.reset();}).catch(function(){show('err',M.err);}).finally(function(){b.disabled=false;b.textContent=M.send;});});})();
