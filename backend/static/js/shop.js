const products = JSON.parse(document.querySelector('#product-data').textContent);
let cart = {};
try { const saved = JSON.parse(localStorage.getItem('dopami-cart') || '{}'); if (saved && typeof saved === 'object') cart = saved; } catch {}
// Remove products deleted by an admin and invalid quantities from older carts.
const available = new Set(products.map(p => String(p.id)));
cart = Object.fromEntries(Object.entries(cart).filter(([id, qty]) => available.has(id) && Number.isInteger(qty) && qty > 0 && qty <= 99));
const money = cents => '$'+(cents/100).toFixed(2);
function update(){localStorage.setItem('dopami-cart',JSON.stringify(cart)); document.querySelector('#count').textContent=Object.values(cart).reduce((a,b)=>a+b,0); const target=document.querySelector('#cart')||document.querySelector('#summary'); let total=0; if(target){target.replaceChildren(); for(const p of products){const qty=cart[p.id]||0;if(!qty)continue;total+=p.cents*qty;const row=document.createElement('div');row.className='cartrow';row.textContent=p.name+' × '+qty+' — '+money(p.cents*qty);if(target.id==='cart'){for(const [label,delta] of [['−',-1],['+',1],['Remove',-qty]]){const btn=document.createElement('button');btn.textContent=label;btn.onclick=()=>change(p.id,delta);row.append(btn);}}target.append(row);}if(!total)target.textContent='Your bag is empty.';document.querySelector('#total').textContent='Total: '+money(total);}const hidden=document.querySelector('#cart-data');if(hidden){hidden.value=JSON.stringify(cart);document.querySelector('#place').disabled=!total;}}
function change(id,delta){cart[id]=Math.min(99,(cart[id]||0)+delta);if(cart[id]<=0)delete cart[id];update();}
document.querySelectorAll('[data-add]').forEach(btn=>btn.onclick=()=>{change(btn.dataset.add,1);document.querySelector('#notice').textContent='Added to your happy bag!';btn.textContent='Added ✓';setTimeout(()=>btn.textContent='Add to bag +',900);});
document.querySelectorAll('.filter').forEach(btn=>btn.onclick=()=>{document.querySelectorAll('.product').forEach(p=>p.hidden=btn.dataset.category!=='All'&&p.dataset.category!==btn.dataset.category);document.querySelectorAll('.filter').forEach(b=>b.classList.toggle('active',b===btn));});
if(document.querySelector('#confirmed'))cart={};update();
