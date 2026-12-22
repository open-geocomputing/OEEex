const menu = document.querySelector('#menu');
const search = document.querySelector('#search');
const statusLine = document.querySelector('[role=status]');
const groups = document.querySelectorAll('details');
const articles = [...document.querySelectorAll('article')];
const links = [...document.querySelectorAll('nav a')];
const main = document.querySelector('main');

function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
}

function filterFeatures() {
  const query = search.value.trim().toLowerCase();
  let count = 0;
  for (const group of groups) {
    const features = [...group.querySelectorAll('a')];
    for (const link of features) {
      const title = document.getElementById(link.hash.slice(1)).querySelector('h1');
      link.hidden = ![link, title, group.querySelector('summary').firstChild].some(element =>
        element.textContent.toLowerCase().includes(query));
    }
    const matches = features.filter(link => !link.hidden).length;
    group.hidden = !matches;
    group.querySelector('small').textContent = matches;
    group.open = query ? !!matches : !!group.querySelector('[aria-current]');
    count += matches;
  }
  statusLine.textContent = query && !count ? 'No matching features' : '';
}

function showPage() {
  const current = articles.find(article => '#' + article.id === location.hash) || articles[0];
  for (const article of articles) article.hidden = article !== current;
  for (const link of links) {
    if (link.hash === '#' + current.id) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  document.title = current.querySelector('h1').textContent + ' | OEEex Docs';
  document.querySelector('header').className = current === articles[0] ? 'home' : 'compact';
  search.value = '';
  filterFeatures();
  setMenu(false);
  window.scrollTo(0, 0);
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
document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#"]');
  if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  if (link.hash !== '#content') {
    if (location.hash !== link.hash) history.pushState(null, '', link.hash);
    showPage();
  }
  main.focus({preventScroll: true});
  if (link.hash === '#content') main.scrollIntoView();
});
window.addEventListener('hashchange', showPage);
document.documentElement.classList.add('js');
document.querySelector('#searchBox').hidden = false;
showPage();
