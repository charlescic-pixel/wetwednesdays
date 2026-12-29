// Burger menu for phones (same idea as the Merlin Fashion template)
const burger = document.querySelector('.burger');
const links = document.querySelector('.nav-links');
burger.addEventListener('click', () => {
  const open = links.classList.toggle('nav-active');
  burger.classList.toggle('toggle', open);
  burger.setAttribute('aria-expanded', open);
});
