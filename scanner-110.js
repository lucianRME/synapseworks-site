// All examples and file links are visible when scripting is unavailable.
const gallery = document.querySelector('.examples');
const selector = gallery.querySelector('select');
const items = Array.from(gallery.querySelectorAll('.example'));

function selectExample(index) {
  selector.selectedIndex = (index + items.length) % items.length;
  items.forEach((item, i) => { item.hidden = i !== selector.selectedIndex; });
}
items.forEach(item => {
  const range = item.querySelector('input');
  const preview = item.querySelector('.reveal');
  range.addEventListener('input', () => {
    preview.style.setProperty('--edge', range.value + '%');
    range.setAttribute('aria-valuetext', range.value + '% left, ' + (100 - range.value) + '% right');
  });
  range.parentElement.hidden = false;
});
selector.addEventListener('change', () => selectExample(selector.selectedIndex));
gallery.querySelectorAll('button').forEach((button, index) => {
  button.addEventListener('click', () => selectExample(selector.selectedIndex + (index ? 1 : -1)));
});
gallery.classList.add('enhanced');
gallery.querySelector('.choices').hidden = false;
selectExample(selector.selectedIndex);
