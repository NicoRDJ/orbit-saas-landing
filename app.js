document.querySelectorAll('.toggle button').forEach(b => b.onclick = () => {
  document.querySelector('.toggle .on').classList.remove('on'); b.classList.add('on');
  document.querySelectorAll('.price').forEach(p => {
    const m = +p.dataset.m; if (!m) return;
    const yearly = b.dataset.y === '1';
    p.innerHTML = `$${yearly ? m * 10 : m}<small>/user/${yearly ? 'yr' : 'mo'}</small>`;
  });
});
document.querySelectorAll('.choose').forEach(b => b.onclick = () => { b.textContent = 'Selected ✓'; });

// Live product preview: cards travel across the board (FLIP animation).
const cols = [...document.querySelectorAll('.board .col')];
let turn = 0;
setInterval(() => {
  const from = cols[[1, 0, 2][turn % 3]], to = cols[[2, 1, 0][turn % 3]];
  const card = from.querySelector('article'); turn++;
  if (!card) return;
  const cards = [...document.querySelectorAll('.board article')];
  const before = new Map(cards.map(c => [c, c.getBoundingClientRect()]));
  to.append(card); card.classList.toggle('done', to === cols[2]);
  cards.forEach(c => {
    const a = before.get(c), b = c.getBoundingClientRect();
    if (a.x !== b.x || a.y !== b.y) c.animate([{ transform: `translate(${a.x - b.x}px, ${a.y - b.y}px)` }, { transform: 'none' }], { duration: 700, easing: 'cubic-bezier(.2,.8,.2,1)' });
  });
  const toast = document.querySelector('.toast');
  if (to === cols[2]) { toast.textContent = `✓ ${card.childNodes[1].textContent} is done`; toast.classList.remove('pop'); void toast.offsetWidth; toast.classList.add('pop'); }
}, 2400);
