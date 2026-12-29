// Product page: big image, thumbnails, full-size viewer. Layout idea follows a typical clothing product page.
const items = {
  tee: {
    title: 'T-shirt',
    desc: 'Front: just the small shield, middle of the chest. Back: the Auckland Bar Tour 2026 list.',
    details: ['Front print: shield, one colour', 'Back print: tour list', 'Oversized fit'],
    images: [
      ['images/photo-white-tee-centre.png', 'Front'],
      ['images/white-tee-back.svg', 'Back'],
      ['images/shield-burgundy-tee.svg', 'Burgundy'],
      ['images/shield-beige-tee.svg', 'Beige']
    ]
  },
  hoodie: {
    title: 'Hoodie',
    desc: 'The shield in the middle of the chest, between the drawstrings.',
    details: ['Front print: shield, one colour', 'Cream'],
    images: [['images/photo-cream-hoodie.png', 'Front']]
  }
};
const key = new URLSearchParams(location.search).get('item');
const item = items[key] || items.tee;
const $ = id => document.getElementById(id);
let i = 0;

document.title = item.title + ' · Wet Wednesdays';
$('title').textContent = $('crumb').textContent = item.title;
$('desc').textContent = item.desc;
item.details.forEach(t => { const li = document.createElement('li'); li.textContent = t; $('details').append(li); });
['S', 'M', 'L', 'XL', '2XL'].forEach(s => { const b = document.createElement('span'); b.textContent = s; $('sizes').append(b); });

function show(n) {
  i = (n + item.images.length) % item.images.length;
  const [src, name] = item.images[i];
  $('mainimg').src = $('lbimg').src = src;
  $('mainimg').alt = $('lbimg').alt = item.title + ', ' + name;
  [...$('thumbs').children].forEach((t, k) => t.classList.toggle('on', k === i));
}
item.images.forEach(([src, name], k) => {
  const b = document.createElement('button');
  b.innerHTML = '<img alt="' + item.title + ', ' + name + '" src="' + src + '">';
  b.onclick = () => show(k);
  $('thumbs').append(b);
});
if (item.images.length < 2) $('thumbs').hidden = true;
show(0);

const lb = $('lb');
$('main').onclick = () => { lb.hidden = false; };
lb.querySelector('.lb-close').onclick = () => { lb.hidden = true; };
lb.querySelector('.lb-prev').onclick = () => show(i - 1);
lb.querySelector('.lb-next').onclick = () => show(i + 1);
lb.addEventListener('click', e => { if (e.target === lb) lb.hidden = true; });
document.addEventListener('keydown', e => {
  if (lb.hidden) return;
  if (e.key === 'Escape') lb.hidden = true;
  if (e.key === 'ArrowLeft') show(i - 1);
  if (e.key === 'ArrowRight') show(i + 1);
});
