document.querySelectorAll('.member-portrait').forEach(portrait => {
  const button = portrait.querySelector('.bio-toggle');
  const bio = portrait.querySelector('.member-bio');
  let pinned = false;
  const show = visible => { bio.hidden = !visible; button.setAttribute('aria-expanded', String(visible)); };
  portrait.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') show(true); });
  portrait.addEventListener('pointerleave', () => { if (!pinned) show(false); });
  button.addEventListener('click', () => { pinned = !pinned; show(pinned); });
  portrait.addEventListener('focusout', event => { if (!portrait.contains(event.relatedTarget)) { pinned = false; show(false); } });
  portrait.addEventListener('keydown', event => { if (event.key === 'Escape') { pinned = false; show(false); } });
});
