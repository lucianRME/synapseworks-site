const watch = document.querySelector('#watch');
const player = document.querySelector('#player');
const clip = player.querySelector('video');
if (player.showModal && clip.canPlayType('video/mp4')) {
  watch.setAttribute('aria-haspopup', 'dialog');
  watch.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    event.preventDefault();
    player.showModal();
    clip.src = watch.href;
    clip.play().catch(() => { /* The native play control remains available. */ });
  });
  player.addEventListener('click', event => {
    if (event.target === player) player.close();
  });
  player.addEventListener('close', () => {
    clip.pause();
    clip.removeAttribute('src');
    clip.load();
  });
}
