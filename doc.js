const menu = document.querySelector('#menu');
const search = document.querySelector('#search');
const statusLine = document.querySelector('[role=status]');
const groups = document.querySelectorAll('details');
function followLegacyLink() {
  const id = location.hash.slice(1);
  const target = [...document.querySelectorAll('nav a')].find(link => link.dataset.id === id);
  if (target) location.replace(target.href);
  if (id === 'PrivacyPolicy') location.replace('privacyPolicy.html');
}

followLegacyLink();
window.addEventListener('hashchange', followLegacyLink);

function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
}

function filterFeatures() {
  const query = search.value.trim().toLowerCase();
  let count = 0;
  for (const group of groups) {
    const features = [...group.querySelectorAll('a')];
    for (const link of features) {
      const terms = [link.textContent, link.dataset.title, group.querySelector('summary').firstChild.textContent];
      link.hidden = !terms.some(term => term.toLowerCase().includes(query));
    }
    const matches = features.filter(link => !link.hidden).length;
    group.hidden = !matches;
    group.querySelector('small').textContent = matches;
    group.open = query ? !!matches : !!group.querySelector('[aria-current]');
    count += matches;
  }
  statusLine.textContent = query && !count ? 'No matching features' : '';
}

menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
search.addEventListener('input', filterFeatures);
document.addEventListener('keydown', event => {
  if (event.key === '/' && event.target !== search && !event.ctrlKey && !event.metaKey && !event.altKey) {
    event.preventDefault();
    setMenu(true);
    search.focus();
  }
});
document.documentElement.classList.add('js');
document.querySelector('#searchBox').hidden = false;
filterFeatures();
