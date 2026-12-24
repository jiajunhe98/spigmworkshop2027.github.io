const menuButton = document.querySelector('.menu-toggle');
const menu = document.getElementById('navigation');

// With scripts disabled, leave the navigation visible at every width.
document.documentElement.classList.add('has-menu');
const closeMenu = () => menuButton.setAttribute('aria-expanded', 'false');
menuButton.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!open));
});
document.addEventListener('click', event => {
  if (!menuButton.contains(event.target)) closeMenu();
});
document.addEventListener('focusin', event => {
  if (event.target !== menuButton && !menu.contains(event.target)) closeMenu();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menuButton.focus();
  }
});
