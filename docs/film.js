// Keep the poster and transcript usable without JavaScript. Fetch just one cut, on play.
(() => {
  const film = document.getElementById('film');
  const poster = film.querySelector('.film-poster');
  const player = film.querySelector('video');
  const error = film.querySelector('.film-error');
  const portrait = matchMedia(poster.querySelector('source').media);

  function play(event) {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button > 0) return;
    // Keep the cover link's normal fragment navigation and browser Back behavior.
    if (event.currentTarget === poster) event.preventDefault();
    if (!player.src) {
      const url = portrait.matches ? poster.dataset.phone : poster.href;
      player.classList.toggle('portrait', portrait.matches);
      player.poster = portrait.matches ? poster.querySelector('source').srcset : poster.querySelector('img').src;
      player.src = url;
      error.querySelector('a').href = url;
      player.hidden = false;
      poster.hidden = true;
    }
    if (event.currentTarget === poster) film.scrollIntoView({block: 'start'});
    player.focus({preventScroll: true});
    player.play().catch(() => { if (player.error) error.hidden = false; });
  }

  player.addEventListener('error', () => { error.hidden = false; });
  poster.addEventListener('click', play);
  document.querySelector('.watch').addEventListener('click', play);
})();
